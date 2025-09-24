import { useState } from "react";

export default function App() {
  const [data, setData] = useState([]);

  const fetchData = async () => {
    const res = await fetch("http://localhost:8000/data");
    const json = await res.json();
    setData(json.data);
  };

  return (
    <div style={{ padding: 24, fontFamily: "sans-serif" }}>
      <h1>React ↔ FastAPI ↔ Postgres</h1>
      <button onClick={fetchData}>Charger données</button>
      <ul>
        {data.map((row) => (
          <li key={row.id}>{row.name}</li>
        ))}
      </ul>
    </div>
  );
}
