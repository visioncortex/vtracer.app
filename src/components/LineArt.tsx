import LoopVideo from "./LoopVideo";
import Wipe from "./Wipe";
import { LINE_ART } from "../site";
import { useCopy } from "../site-copy";

/** Line art to strokes: outlines against strokes up top, then what strokes give you. */
export default function LineArt() {
  const { lineArt } = useCopy();

  return (
    <>
      <figure className="line-art-hero">
        <Wipe
          leftSrc={LINE_ART.outlines}
          rightSrc={LINE_ART.strokes}
          leftLabel={lineArt.outlines}
          rightLabel={lineArt.strokes}
          leftAlt={lineArt.outlinesAlt}
          rightAlt={lineArt.strokesAlt}
          stageAspect={16 / 9}
          aspect={16 / 9}
          focus={{ x: 0.5, y: 0.5, zoom: 1 }}
          initialSplit={50}
        />
      </figure>

      <div className="pencil-grid">
        {LINE_ART.points.map((point, i) => {
          // Words by position from the copy; media from site.ts.
          const text = lineArt.points[i];
          return (
            <article className="showcase-item" key={point.image?.src ?? point.video?.src}>
              <div className="pencil-media">
                {point.image ? (
                  <img
                    src={point.image.src}
                    alt={text.media}
                    width={point.image.width}
                    height={point.image.height}
                    loading="lazy"
                  />
                ) : (
                  point.video && (
                    <LoopVideo {...point.video} label={text.media} controls={false} />
                  )
                )}
              </div>
              <h3>{text.title}</h3>
              <p>{text.body}</p>
            </article>
          );
        })}
      </div>
    </>
  );
}
