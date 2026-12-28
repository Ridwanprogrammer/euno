import { useEffect, useState } from "react";
import { NavLink, useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "../stores/authStore";
import { Button } from "../components/ui/Button";
import { Input } from "../components/ui/Input";
import { Card } from "../components/ui/Card";
import { Lock, Mail } from 'lucide-react';
import { isActiveSessionConflict, isNetworkFailure } from '../lib/authRecovery';

export function Login() {
  const navigate = useNavigate();
  const location = useLocation();
  const { login, user, sendVerification, isConfigured } = useAuth();
  const returnTo = location.state?.from?.pathname || "/dashboard";
  const [formData, setFormData] = useState({ email: "", password: "" });
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [verifyMessage, setVerifyMessage] = useState("");

  useEffect(() => {
    const params = new URLSearchParams(location.search);
    const registered = params.get("registered");
    const reset = params.get("reset");
    const email = params.get("email");
    const verificationSent = params.get("verificationSent");

    if (registered === "true") {
      setSuccess(
        verificationSent === "false"
          ? "Account created, but we couldn't send the verification email. Sign in to request another."
          : "Account created. Check your inbox to verify your email, then sign in."
      );
    }
    if (reset === "true") {
      setSuccess("Password updated. Sign in with your new password.");
    }
    if (email) {
      setFormData((prev) => ({ ...prev, email }));
    }
  }, [location.search]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setSuccess("");
    setIsLoading(true);

    try {
      const signedInUser = await login(formData.email.trim(), formData.password);
      navigate(signedInUser?.emailVerification === false ? "/verify-email" : returnTo, { replace: true });
    } catch (err) {
      setError(
        isActiveSessionConflict(err)
          ? "A different Euno account is already signed in here. Sign out of it before signing in to another account."
          : isNetworkFailure(err)
            ? "The connection was interrupted. Check your internet and try again; Euno will recover a sign-in that already completed."
            : err?.message || "Invalid email or password. Please try again."
      );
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
            <h1 className="text-2xl font-extrabold text-white">Welcome back</h1>
            <p className="text-slate-400 mt-2">
              Sign in to continue your courses and lessons
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-5">
            {error && (
              <div className="p-3 bg-rose-500/10 border border-rose-500/20 rounded-lg text-rose-400 text-sm flex items-center gap-2">
                {error}
              </div>
            )}

            {success && (
              <div className="p-3 bg-cyan-500/10 border border-cyan-500/20 rounded-lg text-cyan-300 text-sm flex items-center gap-2">
                <Mail size={16} aria-hidden="true" />
                {success}
              </div>
            )}

            {!isConfigured && (
              <div className="p-3 bg-amber-500/10 border border-amber-500/20 rounded-lg text-amber-300 text-sm">
                Appwrite is not configured yet. Add your Project ID to <code>.env.local</code>.
              </div>
            )}

            {user && user.emailVerification === false && (
              <div className="p-3 bg-amber-500/10 border border-amber-500/20 rounded-lg text-amber-200 text-sm flex flex-wrap items-center justify-between gap-2">
                <span>Your email isn't verified yet.</span>
                <button
                  type="button"
                  onClick={async () => {
                    try {
                      await sendVerification();
                      setVerifyMessage("Verification email sent.");
                    } catch (err) {
                      setVerifyMessage(err.message || "Could not send the email.");
                    }
                  }}
                  className="text-cyan-300 hover:text-cyan-200 underline"
                >
                  Resend email
                </button>
                {verifyMessage && <span className="w-full text-xs">{verifyMessage}</span>}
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
              placeholder="Enter your password"
              leftIcon={<Lock size={18} />}
              required
              autoComplete="current-password"
              fullWidth
              showPasswordToggle
            />

            <div className="text-right -mt-2">
              <NavLink to="/forgot-password" className="text-cyan-400 hover:text-cyan-300 text-sm">
                Forgot password?
              </NavLink>
            </div>

            <Button
              type="submit"
              variant="primary"
              fullWidth
              loading={isLoading}
            >
              Sign In
            </Button>
          </form>

          <p className="mt-6 text-center text-slate-400 text-sm">
            Don't have an account?{" "}
            <NavLink
              to="/register"
              className="text-cyan-400 hover:text-cyan-300 font-medium"
            >
              Create one
            </NavLink>
          </p>
        </Card>
      </div>
    </div>
  );
}
