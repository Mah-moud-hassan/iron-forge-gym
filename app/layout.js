import "./globals.css";
import Nav from "@/components/Nav";

export const metadata = {
  title: "IRON FORGE — Forge Your Strength",
  description:
    "IRON FORGE gym website built with Next.js: home, classes with days and times, and trainers with their specialties.",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <Nav />
        <main>{children}</main>
        <footer>
          <span className="logo small">
            IRON<span>FORGE</span>
          </span>
          <p>No excuses. Just results.</p>
        </footer>
      </body>
    </html>
  );
}
