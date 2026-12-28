import Link from "next/link";
import { TRAINERS } from "@/lib/data";

export const metadata = { title: "Trainers — IRON FORGE" };

export default function TrainersPage() {
  return (
    <>
      <section className="page-head">
        <p className="kicker">Meet the coaches</p>
        <h1>
          Our <span>Trainers</span>
        </h1>
        <p className="slogan">Three specialists. One goal: your progress.</p>
      </section>

      <section className="cards trainers">
        {TRAINERS.map((trainer) => (
          <article className="card trainer" key={trainer.name}>
            <div className="avatar">{trainer.initials}</div>
            <h2>{trainer.name}</h2>
            <p className="specialty">{trainer.specialty}</p>
            <p className="desc">{trainer.bio}</p>
          </article>
        ))}
      </section>

      <div className="back-row">
        <Link className="btn outline" href="/">
          ← Back to Home
        </Link>
      </div>
    </>
  );
}
