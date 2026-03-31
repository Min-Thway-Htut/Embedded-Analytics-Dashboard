import { useState } from "react";

function App() {

  const [date, setDate] = useState("");
  const [amount, setAmount] = useState("");

  const handleSubmit = async () => {
    await fetch("http://localhost:8000/sales", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        sale_date: date,
        amount: parseInt(amount)
      })
    });
    alert("Sale added!");
  };

  return (
    <div style={{padding: 20}}>
      <h1>Daily Sales Tracker</h1>
      <input type="date" value={date} onChange={e => setDate(e.target.value)} />
      <input type="number" value={amount} onChange={e => setAmount(e.target.value)} placeholder="Amount" />
      <button onClick={handleSubmit}>Add Sale</button>

      <h2>Sales Dashboard</h2>
       <iframe
        src="http://localhost:3000/dashboard/new?orgId=1&from=now-6h&to=now&timezone=browser&editPanel=1&tab=queries"
        width="100%"
        height="600"
        frameBorder="0"
      />
    </div>
  )
}

export default App
