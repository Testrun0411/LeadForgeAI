import type { Metadata } from "next";
import "./styles.css";

export const metadata: Metadata = {
  title: "LeadForgeAI",
  description: "Public business contact discovery, organized responsibly.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
