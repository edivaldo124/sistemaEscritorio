import NextAuth, { type NextAuthOptions } from "next-auth";
import CredentialsProvider from "next-auth/providers/credentials";

const authOptions: NextAuthOptions = {
  session: {
    strategy: "jwt",
  },
  pages: {
    signIn: "/login",
  },
  providers: [
    CredentialsProvider({
      name: "Credencial Institucional MFV Advocacia",
      credentials: {
        email: { label: "E-mail Institucional", type: "email" },
        oabOuCodigo: { label: "Inscrição OAB/PB ou Código de Acesso", type: "password" },
      },
      // Login desativado: esta interface Next é legada e aceitava qualquer e-mail cadastrado, sem senha.
      // O acesso ao sistema interno é pelo Flask (servidor.py), com senha por usuário.
      async authorize() {
        return null;
      },
    }),
  ],
  callbacks: {
    async jwt({ token, user }) {
      if (user) {
        token.role = (user as unknown as { role?: string }).role;
        token.oab = (user as unknown as { oab?: string | null }).oab;
      }
      return token;
    },
    async session({ session, token }) {
      if (session.user) {
        (session.user as unknown as { role?: unknown }).role = token.role;
        (session.user as unknown as { oab?: unknown }).oab = token.oab;
      }
      return session;
    },
  },
};

const handler = NextAuth(authOptions);
export { handler as GET, handler as POST };
