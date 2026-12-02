/**
 * The MCP server instance: the official SDK's low-level Server, answering from tools.ts.
 *
 * A new instance is created for each request by the stateless handler; it holds no state of
 * its own. The low-level Server is used rather than McpServer so tool schemas come straight
 * from the shared contract and errors keep the codes the local server uses.
 */
import { ProtocolError, Server } from '@modelcontextprotocol/server';
import type { Resource, Tool } from '@modelcontextprotocol/server';
import { CONTRACT, INTERNAL_ERROR, RESOURCES, TOOLS, ToolError } from './contract.ts';
import { callTool, readResource } from './tools.ts';
import { UpstreamError } from './upstream.ts';
import type { Upstream } from './upstream.ts';
import { VERSION } from './version.ts';

function asProtocolError(error: unknown): ProtocolError {
  if (error instanceof ToolError) return new ProtocolError(error.code, error.message);
  if (error instanceof UpstreamError) {
    return new ProtocolError(INTERNAL_ERROR, `${error.message}; the knowledge source is unavailable, try again later`);
  }
  return new ProtocolError(INTERNAL_ERROR, 'internal error');
}

export function createServer(upstream: Upstream): Server {
  const server = new Server(
    { name: CONTRACT.server_name, version: VERSION },
    { capabilities: { tools: {}, resources: {} }, instructions: CONTRACT.instructions },
  );
  server.setRequestHandler('tools/list', async () => ({ tools: TOOLS as unknown as Tool[] }));
  server.setRequestHandler('tools/call', async (request) => {
    try {
      const text = await callTool(upstream, request.params.name, request.params.arguments);
      return server.projectCallToolResult({ content: [{ type: 'text', text }] }, undefined);
    } catch (error) {
      throw asProtocolError(error);
    }
  });
  server.setRequestHandler('resources/list', async () => ({ resources: RESOURCES as unknown as Resource[] }));
  server.setRequestHandler('resources/read', async (request) => {
    try {
      const { mimeType, text } = await readResource(upstream, request.params.uri);
      return { contents: [{ uri: request.params.uri, mimeType, text }] };
    } catch (error) {
      throw asProtocolError(error);
    }
  });
  return server;
}
