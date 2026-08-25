import { AbsoluteFill, CalculateMetadataFunction, Composition, Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import React from "react";

type Props = {};

const calculateMetadata: CalculateMetadataFunction<Props> = () => {
  return {};
};

export const MyComposition = () => {
  return (
    <Composition
      id="HelloShravan"
      component={HelloShravanComponent}
      durationInFrames={150}
      fps={30}
      width={1920}
      height={1080}
      calculateMetadata={calculateMetadata}
    />
  );
};

const HelloShravanComponent: React.FC<Props> = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // "Hello" Animation (Fades and slides up from frame 10 to 40)
  const helloOpacity = interpolate(frame - 10, [0, 20], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.16, 1, 0.3, 1),
  });
  const helloTranslateY = interpolate(frame - 10, [0, 20], [50, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.16, 1, 0.3, 1),
  });

  // "this is" Animation (Fades and slides up from frame 25 to 55)
  const thisIsOpacity = interpolate(frame - 25, [0, 20], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.16, 1, 0.3, 1),
  });
  const thisIsTranslateY = interpolate(frame - 25, [0, 20], [50, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.16, 1, 0.3, 1),
  });

  // "shravan" Animation (Spring zoom-in starting from frame 45)
  const shravanScale = spring({
    frame: frame - 45,
    fps,
    config: {
      damping: 10,
      mass: 0.5,
      stiffness: 100,
    },
  });

  // Background smooth color shift driven by the current frame
  const bgShift = interpolate(frame, [0, 150], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill
      style={{
        display: "flex",
        flexDirection: "column",
        justifyContent: "center",
        alignItems: "center",
        background: `radial-gradient(circle, hsl(260, 50%, 15%) 0%, hsl(${260 + bgShift * 0.2}, 60%, 5%) 100%)`,
        fontFamily: "'Outfit', 'Inter', -apple-system, sans-serif",
        color: "#ffffff",
      }}
    >
      {/* Outer wrapper to keep elements centered */}
      <div style={{ textAlign: "center" }}>
        
        {/* Hello Text */}
        <div
          style={{
            fontSize: "72px",
            fontWeight: 300,
            opacity: helloOpacity,
            transform: `translateY(${helloTranslateY}px)`,
            letterSpacing: "4px",
            textTransform: "uppercase",
            color: "#e2e8f0",
            marginBottom: "10px",
          }}
        >
          Hello
        </div>

        {/* this is Text */}
        <div
          style={{
            fontSize: "48px",
            fontWeight: 400,
            opacity: thisIsOpacity,
            transform: `translateY(${thisIsTranslateY}px)`,
            color: "#a0aec0",
            letterSpacing: "2px",
            marginBottom: "30px",
          }}
        >
          this is
        </div>

        {/* SHRAVAN Text with bright glowing text gradient and spring scaling */}
        <div
          style={{
            fontSize: "140px",
            fontWeight: 900,
            transform: `scale(${shravanScale})`,
            letterSpacing: "8px",
            textTransform: "uppercase",
            background: "linear-gradient(to right, #ec4899, #8b5cf6, #3b82f6)",
            WebkitBackgroundClip: "text",
            WebkitTextFillColor: "transparent",
            filter: "drop-shadow(0 0 30px rgba(139, 92, 246, 0.4))",
          }}
        >
          shravan
        </div>

      </div>
    </AbsoluteFill>
  );
};
