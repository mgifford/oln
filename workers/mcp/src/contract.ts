/**
 * The shared MCP contract: tool names, descriptions, input schemas and limits.
 *
 * Loaded from the repository's schemas/mcp-tools.json, the same file the local Python
 * server (core/mcp_server.py) loads. Argument checking here follows the Python rules
 * exactly, so both servers accept and refuse the same calls with the same messages.
 */
import contract from '../../../schemas/mcp-tools.json' with { type: 'json' };

export interface ToolDefinition {
  name: string;
  description: string;
  annotations?: {
    readOnlyHint?: boolean;
    destructiveHint?: boolean;
    idempotentHint?: boolean;
    openWorldHint?: boolean;
  };
  inputSchema: {
    type: 'object';
    properties: Record<string, PropertySchema>;
    required: string[];
  };
}

export interface PropertySchema {
  type: 'string' | 'integer' | 'boolean';
  maxLength?: number;
  minimum?: number;
  maximum?: number;
  description?: string;
}

export interface ResourceDefinition {
  uri: string;
  name: string;
  mimeType: string;
  description: string;
}

export const CONTRACT = contract as unknown as {
  server_name: string;
  instructions: string;
  limits: Record<string, number>;
  tools: ToolDefinition[];
  resources: ResourceDefinition[];
};
export const LIMITS = CONTRACT.limits;
export const TOOLS = CONTRACT.tools;
export const RESOURCES = CONTRACT.resources;
const SCHEMAS = new Map(TOOLS.map((tool) => [tool.name, tool.inputSchema]));

export const INVALID_PARAMS = -32602;
export const INTERNAL_ERROR = -32603;

/** An error answered as a JSON-RPC error, with the same code and message as Python. */
export class ToolError extends Error {
  readonly code: number;
  constructor(code: number, message: string) {
    super(message);
    this.code = code;
  }
}

/** Python's repr() of a string, for messages that must match the local server. */
export function pyRepr(value: unknown): string {
  if (typeof value !== 'string') return String(value);
  const quote = value.includes("'") && !value.includes('"') ? '"' : "'";
  let out = '';
  for (const char of value) {
    const code = char.codePointAt(0) ?? 0;
    if (char === '\\') out += '\\\\';
    else if (char === quote) out += `\\${quote}`;
    else if (char === '\n') out += '\\n';
    else if (char === '\r') out += '\\r';
    else if (char === '\t') out += '\\t';
    else if (code < 0x20 || code === 0x7f) out += `\\x${code.toString(16).padStart(2, '0')}`;
    else out += char;
  }
  return quote + out + quote;
}

/** Length in Unicode code points, as Python's len() counts a string. */
export function codePointLength(text: string): number {
  let length = text.length;
  for (let index = 0; index < text.length; index += 1) {
    const code = text.charCodeAt(index);
    if (code >= 0xdc00 && code <= 0xdfff && index > 0) {
      const previous = text.charCodeAt(index - 1);
      if (previous >= 0xd800 && previous <= 0xdbff) length -= 1;
    }
  }
  return length;
}

export function isKnownTool(name: string): boolean {
  return SCHEMAS.has(name);
}

export type Arguments = Record<string, string | number | boolean>;

/** Check arguments against the shared schema; unknown names are ignored. */
export function checkArguments(name: string, args: unknown): Arguments {
  const schema = SCHEMAS.get(name);
  if (!schema) throw new ToolError(INVALID_PARAMS, `unknown tool ${pyRepr(name)}`);
  if (args === undefined || args === null) args = {};
  if (typeof args !== 'object' || Array.isArray(args)) {
    throw new ToolError(INVALID_PARAMS, 'arguments must be an object');
  }
  const given = args as Record<string, unknown>;
  for (const key of schema.required) {
    if (given[key] === undefined || given[key] === null) {
      throw new ToolError(INVALID_PARAMS, `missing required argument ${pyRepr(key)}`);
    }
  }
  const checked: Arguments = {};
  for (const [key, spec] of Object.entries(schema.properties)) {
    const value = given[key];
    if (value === undefined || value === null) continue;
    if (spec.type === 'string') {
      if (typeof value !== 'string') {
        throw new ToolError(INVALID_PARAMS, `argument ${pyRepr(key)} must be a string`);
      }
      if (spec.maxLength !== undefined && codePointLength(value) > spec.maxLength) {
        throw new ToolError(INVALID_PARAMS,
          `argument ${pyRepr(key)} is longer than ${spec.maxLength} characters`);
      }
      checked[key] = value;
    } else if (spec.type === 'boolean') {
      if (typeof value !== 'boolean') {
        throw new ToolError(INVALID_PARAMS, `argument ${pyRepr(key)} must be a boolean`);
      }
      checked[key] = value;
    } else {
      if (typeof value !== 'number' || !Number.isInteger(value)) {
        throw new ToolError(INVALID_PARAMS, `argument ${pyRepr(key)} must be an integer`);
      }
      checked[key] = value;
    }
  }
  return checked;
}

/** Missing or 0 means the default; anything else is clamped into range. */
export function intArg(args: Arguments, key: string, fallback: number, maximum: number,
                       minimum = 1): number {
  const value = (args[key] as number | undefined) || fallback;
  return Math.min(Math.max(value, minimum), maximum);
}

/** Compact JSON, as Python's json.dumps(..., separators=(',', ':')). */
export function compact(payload: unknown): string {
  return JSON.stringify(payload);
}

/** Refuse, rather than truncate, a result over the shared size limit. */
export function bounded(text: string, hint = 'narrow the request'): string {
  const length = codePointLength(text);
  if (length > LIMITS.result_max_chars) {
    throw new ToolError(INTERNAL_ERROR,
      `result is ${length} characters, over the limit of ${LIMITS.result_max_chars}; ${hint}`);
  }
  return text;
}
