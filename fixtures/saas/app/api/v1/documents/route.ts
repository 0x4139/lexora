// Public REST API (documented in openapi.yaml): business customers push documents for summarisation.
export async function GET(req: Request) {
  const key = req.headers.get("authorization");
  if (!key) return new Response("Unauthorized", { status: 401 });
  return Response.json({ documents: [] });
}

export async function POST(req: Request) {
  const key = req.headers.get("authorization");
  if (!key) return new Response("Unauthorized", { status: 401 });
  const body = await req.json();
  return Response.json({ id: "doc_1", title: body.title }, { status: 201 });
}
