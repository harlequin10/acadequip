"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";

export default function Dashboard() {
  const [authorized, setAuthorized] = useState<boolean | null>(null);
  const router = useRouter();

  useEffect(() => {
    const token = localStorage.getItem("token");

    if (!token) {
      setAuthorized(false);
      setTimeout(() => router.push("/login"), 600);
      return;
    }

    fetch("http://localhost:8000/auth/me", {
      headers: { Authorization: `Bearer ${token}` },
    })
      .then((res) => {
        if (!res.ok) throw new Error("Invalid token");
        return res.json();
      })
      .then(() => setAuthorized(true))
      .catch(() => {
        localStorage.removeItem("token");
        setAuthorized(false);
        setTimeout(() => router.push("/login"), 600);
      });
  }, [router]);

  if (authorized === null)
    return (
      <div className="flex items-center justify-center h-screen text-gray-600">
        Checking auth...
      </div>
    );

  if (!authorized)
    return (
      <div className="flex items-center justify-center h-screen text-gray-600">
        Not authorized. Redirecting...
      </div>
    );

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col items-center p-6">
      <div className="bg-white shadow-lg rounded-lg w-full max-w-2xl p-8 text-center">
        <h1 className="text-4xl font-bold mb-3">Dashboard</h1>
        <p className="text-gray-700 mb-6">Welcome! You are successfully logged in.</p>

        <button
          onClick={() => {
            localStorage.removeItem("token");
            router.push("/login");
          }}
          className="px-5 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition"
        >
          Logout
        </button>
      </div>
    </div>
  );
}
