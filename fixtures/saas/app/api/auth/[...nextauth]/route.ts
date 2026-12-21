import NextAuth from "next-auth";
import CredentialsProvider from "next-auth/providers/credentials";

const handler = NextAuth({
  providers: [CredentialsProvider({ name: "Cont companie", credentials: { email: {}, password: {} }, authorize: async () => null })],
});

export { handler as GET, handler as POST };
