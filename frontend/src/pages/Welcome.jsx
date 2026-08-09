import { useState } from "react";
import { createUser } from "../services/api";

function Welcome({ onUserCreated }) {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    target_role: "",
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const user = await createUser(formData);

      localStorage.setItem("user_id", user.id);

      onUserCreated(user);
    } catch (err) {
      console.error(err);
      setError("Unable to create user.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center">
      <div className="w-full max-w-md bg-slate-900 p-8 rounded-xl border border-slate-800">
        <h1 className="text-3xl font-bold text-white">
          RoleSight
        </h1>

        <p className="text-slate-400 mt-2 mb-8">
          Create your profile to get started.
        </p>

        <form onSubmit={handleSubmit} className="space-y-5">
          <input
            name="name"
            placeholder="Name"
            value={formData.name}
            onChange={handleChange}
            required
            className="w-full p-3 rounded-lg bg-slate-800 text-white"
          />

          <input
            name="email"
            type="email"
            placeholder="Email"
            value={formData.email}
            onChange={handleChange}
            required
            className="w-full p-3 rounded-lg bg-slate-800 text-white"
          />

          <input
            name="target_role"
            placeholder="Target Role"
            value={formData.target_role}
            onChange={handleChange}
            required
            className="w-full p-3 rounded-lg bg-slate-800 text-white"
          />

          {error && (
            <p className="text-red-400">{error}</p>
          )}

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-blue-600 hover:bg-blue-500 text-white font-medium p-3 rounded-lg cursor-pointer"
          >
            {loading ? "Creating..." : "Get Started"}
          </button>
        </form>
      </div>
    </div>
  );
}

export default Welcome;