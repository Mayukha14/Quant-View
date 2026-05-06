"use client";

import { useEffect, useState } from "react";

import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

const data = [
  { month: "Jan", value: 10000 },
  { month: "Feb", value: 12000 },
  { month: "Mar", value: 15000 },
  { month: "Apr", value: 17000 },
  { month: "May", value: 22000 },
  { month: "Jun", value: 26000 },
];

export default function Home() {

  const [backendMessage, setBackendMessage] = useState("");
  const [stocks, setStocks] = useState<any[]>([]);
  const [predictions, setPredictions] = useState<any[]>([]);

  useEffect(() => {

    fetch("http://127.0.0.1:8000")
      .then((res) => res.json())
      .then((data) => {
        setBackendMessage(data.message);
      });
      fetch("http://127.0.0.1:8000/stocks")
  .then((res) => res.json())
  .then((data) => {
    setStocks(data);
  });
  fetch("http://127.0.0.1:8000/predictions")
  .then((res) => res.json())
  .then((data) => {
    setPredictions(data);
  });

  }, []);

  return (
    <main className="min-h-screen bg-black text-white p-8">

      <h1 className="text-5xl font-bold mb-2">
        Quant View
      </h1>

      <p className="text-gray-400 mb-10">
        AI Portfolio Simulator Dashboard
      </p>

      {/* Backend Status */}
      <div className="bg-blue-900 p-4 rounded-2xl mb-8">
        <p className="font-semibold">
          Backend Status:
        </p>

        <p className="text-blue-200">
          {backendMessage}
        </p>
      </div>

      {/* Top Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">

        <div className="bg-zinc-900 p-6 rounded-2xl">
          <h2 className="text-xl font-semibold mb-2">
            Portfolio Value
          </h2>

          <p className="text-4xl font-bold text-green-400">
            $26,000
          </p>
        </div>

        <div className="bg-zinc-900 p-6 rounded-2xl">
          <h2 className="text-xl font-semibold mb-2">
            Profit / Loss
          </h2>

          <p className="text-4xl font-bold text-green-400">
            +160%
          </p>
        </div>

      </div>

      {/* Strategy Section */}
      <div className="bg-zinc-900 p-6 rounded-2xl mb-8">

        <h2 className="text-2xl font-semibold mb-4">
          Active Strategy
        </h2>

        <div className="space-y-2 text-gray-300">
          <p>Strategy: AI Momentum</p>
          <p>Risk Level: Medium</p>
          <p>Sector Focus: AI + Tech</p>
        </div>

      </div>

      {/* Holdings */}
      <div className="bg-zinc-900 p-6 rounded-2xl mb-8">
        <h2 className="text-2xl font-semibold mb-4">
          Current Holdings
        </h2>

        <div className="space-y-4">

  {stocks.map((stock, index) => (

    <div
      key={index}
      className="bg-zinc-800 p-4 rounded-xl"
    >

      <p className="font-bold text-lg">
        {stock.ticker}
      </p>

      <p className="text-gray-400">
        {stock.name}
      </p>

      <p className="text-green-400">
        ${stock.price}
      </p>

      <p className="text-sm text-gray-500">
        {stock.sector}
      </p>

    </div>

  ))}

</div>
      </div>
      <div className="bg-zinc-900 p-6 rounded-2xl mt-6">

  <h2 className="text-2xl font-bold mb-4">
    AI Prediction History
  </h2>

  <div className="space-y-4">

    {predictions.map((item, index) => (

      <div
        key={index}
        className="bg-zinc-800 p-4 rounded-xl"
      >

        <div className="flex justify-between">

          <div>

            <p className="font-bold text-lg">
              {item.ticker}
            </p>

            <p className="text-sm text-gray-400">
              {item.explanation}
            </p>

          </div>

          <div className="text-right">

            <p className="text-green-400 font-bold">
              {item.prediction}
            </p>

            <p className="text-sm text-gray-400">
              {(item.confidence * 100).toFixed(1)}%
            </p>

          </div>

        </div>

      </div>

    ))}

  </div>

</div>

      {/* Chart */}
      <div className="bg-zinc-900 p-6 rounded-2xl">

        <h2 className="text-2xl font-semibold mb-4">
          Portfolio Growth
        </h2>

        <div className="h-96">

          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={data}>

              <XAxis dataKey="month" />
              <YAxis />
              <Tooltip />

              <Line
                type="monotone"
                dataKey="value"
                stroke="#4ade80"
                strokeWidth={3}
              />

            </LineChart>
          </ResponsiveContainer>

        </div>
      </div>

    </main>
  );
}
