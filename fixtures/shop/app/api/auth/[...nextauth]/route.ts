import NextAuth from "next-auth";
import Credentials from "next-auth/providers/credentials";
import { findCustomer } from "../../../../lib/customers";

const handler = NextAuth({
  providers: [
    Credentials({
      credentials: { email: {}, password: {} },
      authorize: async (credentials) => findCustomer(credentials?.email, credentials?.password),
    }),
  ],
  pages: { signIn: "/cont" },
});

export { handler as GET, handler as POST };
