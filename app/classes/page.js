import Link from "next/link";
import { CLASSES } from "@/lib/data";

export const metadata = { title: "Classes — IRON FORGE" };

export default function ClassesPage() {
  return (
    <>
      <section className="page-head">
        <p className="kicker">Train with us</p>
        <h1>
          Our <span>Classes</span>
        </h1>
        <p className="slogan">
          Four classes, every week. Pick your battle and show up.
        </p>
      </section>

      <section className="cards">
        {CLASSES.map((gymClass, index) => (
          <article className="card" key={gymClass.name}>
            <div className="card-number">0{index + 1}</div>
            <h2>{gymClass.name}</h2>
            <p className="desc">{gymClass.description}</p>
            <div className="meta">
              <span>Days</span>
              <strong>{gymClass.days}</strong>
            </div>
            <div className="meta">
              <span>Time</span>
              <strong>{gymClass.time}</strong>
            </div>
            <div className="meta">
              <span>Level</span>
              <strong>{gymClass.level}</strong>
            </div>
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
