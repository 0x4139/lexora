import { ServerClient } from "postmark";

const client = new ServerClient(process.env.POSTMARK_SERVER_TOKEN!);

// Transactional e-mail only: invitations, password resets, invoices.
export async function sendInvitation(to: string, workspace: string, link: string) {
  await client.sendEmail({
    From: "notificari@exemplu-docs.ro",
    To: to,
    Subject: `Invitație în spațiul de lucru ${workspace}`,
    TextBody: `Ați fost invitat în ${workspace}: ${link}`,
  });
}
