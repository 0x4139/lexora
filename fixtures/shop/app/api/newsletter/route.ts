import mailchimp from "@mailchimp/mailchimp_marketing";

mailchimp.setConfig({ apiKey: process.env.MAILCHIMP_API_KEY, server: "us21" });

export async function POST(req: Request) {
  const form = await req.formData();
  await mailchimp.lists.addListMember(process.env.MAILCHIMP_LIST_ID!, {
    email_address: String(form.get("email")),
    status: "pending", // double opt-in
  });
  return Response.redirect("/newsletter/confirmare", 303);
}
