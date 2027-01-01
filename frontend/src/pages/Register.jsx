import { useState } from "react";
import { NavLink, useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "../stores/authStore";
import { Button } from "../components/ui/Button";
import { Input } from "../components/ui/Input";
import { AuthLayout } from "../components/layout/AuthLayout";
import { GoogleSignInButton } from "../components/GoogleSignInButton";
import { Lock, Mail } from 'lucide-react';
import { isNetworkFailure } from '../lib/authRecovery';

export function Register() {
  const navigate = useNavigate();
  const location = useLocation();
  const { register } = useAuth();
  const [formData, setFormData] = useState({
    email: "",
    password: "",
    confirmPassword: "",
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
        email: formData.email.trim(),
        password: formData.password,
      });

      navigate("/onboarding", { replace: true, state: location.state });
    } catch (err) {
      setError(
        isNetworkFailure(err)
          ? "The connection was interrupted. Try again; Euno will recover an account that was already created."
          : err.message || "Registration failed. Please try again."
      );
    } finally {
      setIsLoading(false);
    }
  };

  const handleChange = (e) => {
    setFormData((prev) => ({ ...prev, [e.target.name]: e.target.value }));
  };

  return (
    <AuthLayout
      title="Create your account"
      description="Set up your Euno study space."
      footer={(
        <p>
          Already have an account?{' '}
          <NavLink to="/login" className="auth-link">Sign in</NavLink>
        </p>
      )}
    >
      <GoogleSignInButton />

      <form onSubmit={handleSubmit} className="auth-form">
            {error && (
              <div className="p-3 bg-rose-500/10 border border-rose-500/20 rounded-lg text-rose-400 text-sm flex items-center gap-2">
                <Lock size={16} aria-hidden="true" />
                {error}
              </div>
            )}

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
      </form>
    </AuthLayout>
  );
}
