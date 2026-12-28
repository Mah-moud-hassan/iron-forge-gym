import Link from "next/link";
import { GYM_NAME, SLOGAN } from "@/lib/data";

export default function HomePage() {
  return (
    <>
      <section className="hero">
        <p className="kicker">No excuses. Just results.</p>
        <h1>
          Forge Your
          <br />
          <span>Strength</span>
        </h1>
        <p className="slogan">
          {GYM_NAME} — {SLOGAN}. Train hard, stay consistent, and let our
          coaches push you past your limits.
        </p>
        <div className="hero-actions">
          <Link className="btn primary" href="/classes">
            View Classes
          </Link>
          <Link className="btn outline" href="/trainers">
            Our Trainers
          </Link>
        </div>
      </section>

      <section className="strip">
        <div className="strip-item">
          <strong>4</strong>
          <span>Weekly classes</span>
        </div>
        <div className="strip-item">
          <strong>3</strong>
          <span>Expert trainers</span>
        </div>
        <div className="strip-item">
          <strong>7</strong>
          <span>Days a week</span>
        </div>
        <div className="strip-item">
          <strong>100%</strong>
          <span>Commitment</span>
        </div>
      </section>
    </>
  );
}
