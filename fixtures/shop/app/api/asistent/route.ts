import OpenAI from "openai";

const client = new OpenAI();

// Product assistant: answers customer questions about the catalogue.
export async function POST(req: Request) {
  const { question } = await req.json();
  const answer = await client.responses.create({ model: "gpt-4.1-mini", input: question });
  return Response.json({ answer: answer.output_text });
}
