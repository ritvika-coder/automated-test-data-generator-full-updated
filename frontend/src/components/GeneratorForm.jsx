import React, { useState } from 'react';
import api from '../services/api';

export default function GeneratorForm() {
  const [count, setCount] = useState(5);
  const [data, setData] = useState([]);

  const handleGenerate = async () => {
    const res = await api.get(`/generate?count=${count}`);
    setData(res.data);
  };

  return (
    <div>
      <input type="number" value={count} onChange={e => setCount(e.target.value)} />
      <button onClick={handleGenerate}>Generate</button>
      <pre>{JSON.stringify(data, null, 2)}</pre>
    </div>
  );
}
