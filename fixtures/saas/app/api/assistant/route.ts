import { openai } from "@ai-sdk/openai";
import { streamText } from "ai";

// Document assistant: summarises and answers questions about a customer's uploaded documents.
export async function POST(req: Request) {
  const { messages } = await req.json();
  const result = streamText({ model: openai("gpt-4.1-mini"), messages });
  return result.toDataStreamResponse();
}
