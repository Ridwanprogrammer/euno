import { useState } from "react";
import { NavLink, useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "../stores/authStore";
import { Button } from "../components/ui/Button";
import { Input } from "../components/ui/Input";
import { Card } from "../components/ui/Card";
import { Lock, Mail, User } from 'lucide-react';

export function Register() {
  const navigate = useNavigate();
  const location = useLocation();
  const { register } = useAuth();
  const [formData, setFormData] = useState({
    username: "",
    email: "",
    password: "",
    confirmPassword: "",
    full_name: "",
  });
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  const score = (() => {
    const p = formData.password;
    if (!p) return 0;
    let s = 0;
    if (p.length >= 8) s += 1;
    if (p.length >= 12) s += 1;
    if (/[A-Z]/.test(p) && /[a-z]/.test(p)) s += 1;
    if (/\d/.test(p)) s += 1;
    if (/[^A-Za-z0-9]/.test(p)) s += 1;
    return s;
  })();
  const strength = ["Too short", "Weak", "Fair", "Good", "Strong", "Excellent"][score];
  const strengthColor = ["bg-rose-500", "bg-rose-500", "bg-amber-500", "bg-yellow-400", "bg-cyan-400", "bg-cyan-400"][score];

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");

    if (formData.password !== formData.confirmPassword) {
      setError("Passwords do not match.");
      return;
    }

    if (formData.password.length < 8) {
      setError("Password must be at least 8 characters.");
      return;
    }

    setIsLoading(true);

    try {
      await register({
        username: formData.username.trim(),
        email: formData.email.trim(),
        password: formData.password,
        full_name: formData.full_name.trim(),
      });

      navigate(`/login?registered=true&email=${encodeURIComponent(formData.email.trim())}`, { state: location.state });
    } catch (err) {
      setError(err.message || "Registration failed. Please try again.");
    } finally {
      setIsLoading(false);
    }
  };

  const handleChange = (e) => {
    setFormData((prev) => ({ ...prev, [e.target.name]: e.target.value }));
  };

  return (
    <div
      className="min-h-screen flex items-center justify-center p-4 bg-cover bg-center bg-fixed"
      style={{
        backgroundImage:
          "linear-gradient(135deg, rgba(6,16,28,0.72), rgba(10,23,41,0.58)), url('/images/bg-auth-calm.jpg')",
      }}
    >
      <div className="w-full max-w-md">
        <Card variant="strong" padding="lg" className="animate-slide-up">
          <div className="text-center mb-8">
            <div className="inline-flex items-center justify-center w-16 h-16 rounded-2xl mx-auto mb-4 bg-slate-900/80 border border-cyan-500/30 shadow-[0_0_18px_rgba(1,169,254,0.3)]">
              <img src="/icons/logo-green-mark.png" alt="Euno logo" className="w-10 h-10 object-contain" />
            </div>
            <h1 className="text-2xl font-extrabold text-white">
              Create your account
            </h1>
            <p className="text-slate-400 mt-2">
              Join Euno and start learning smarter
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-5">
            {error && (
              <div className="p-3 bg-rose-500/10 border border-rose-500/20 rounded-lg text-rose-400 text-sm flex items-center gap-2">
                <Lock size={16} aria-hidden="true" />
                {error}
              </div>
            )}

            <Input
              label="Full Name"
              name="full_name"
              type="text"
              value={formData.full_name}
              onChange={handleChange}
              placeholder="Enter your full name"
              leftIcon={<User size={18} />}
              required
              autoComplete="name"
              fullWidth
            />

            <Input
              label="Username"
              name="username"
              type="text"
              value={formData.username}
              onChange={handleChange}
              placeholder="Choose a username"
              leftIcon={<User size={18} />}
              required
              autoComplete="username"
              fullWidth
            />

            <Input
              label="Email"
              name="email"
              type="email"
              value={formData.email}
              onChange={handleChange}
              placeholder="Enter your email"
              leftIcon={<Mail size={18} />}
              required
              autoComplete="email"
              fullWidth
            />

            <Input
              label="Password"
              name="password"
              type="password"
              value={formData.password}
              onChange={handleChange}
              placeholder="Create a password (min 8 chars)"
              leftIcon={<Lock size={18} />}
              required
              autoComplete="new-password"
              fullWidth
              showPasswordToggle
              hint="At least 8 characters"
            />

            {formData.password && (
              <div className="-mt-3 space-y-1">
                <div className="flex gap-1">
                  {[1, 2, 3, 4, 5].map((i) => (
                    <div key={i} className={`h-1 flex-1 rounded-full ${i <= score ? strengthColor : "bg-slate-700"}`} />
                  ))}
                </div>
                <p className="text-xs text-slate-400">Password strength: <span className="text-slate-300">{strength}</span></p>
              </div>
            )}

            <Input
              label="Confirm Password"
              name="confirmPassword"
              type="password"
              value={formData.confirmPassword}
              onChange={handleChange}
              placeholder="Confirm your password"
              leftIcon={<Lock size={18} />}
              required
              autoComplete="new-password"
              fullWidth
              showPasswordToggle
            />

            <Button
              type="submit"
              variant="primary"
              fullWidth
              loading={isLoading}
            >
              Create Account
            </Button>
            <p className="text-xs text-slate-500 text-center">
              We'll email you a verification link. Password reset is available from the sign-in page.
            </p>
          </form>

          <p className="mt-6 text-center text-slate-400 text-sm">
            Already have an account?{" "}
            <NavLink
              to="/login"
              className="text-cyan-400 hover:text-cyan-300 font-medium"
            >
              Sign in
            </NavLink>
          </p>
        </Card>
      </div>
    </div>
  );
}
