export default function HomePage() {
  return (
    <main style={{ minHeight: "100vh", display: "grid", placeItems: "center", padding: 24 }}>
      <div style={{ maxWidth: 840 }}>
        <p style={{ color: "#67e8f9", textTransform: "uppercase", letterSpacing: "0.2em", fontSize: 12 }}>Native Web App Starter</p>
        <h1>ecom_aggs</h1>
        <p style={{ color: "#cbd5e1", lineHeight: 1.7 }}>
          Generated with a lightweight Next.js, TypeScript strict and Tailwind-ready baseline.
        </p>
      </div>
    </main>
  );
}
