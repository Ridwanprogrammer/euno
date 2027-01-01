import { useEffect, useState } from "react";
import { NavLink, useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "../stores/authStore";
import { Button } from "../components/ui/Button";
import { Input } from "../components/ui/Input";
import { AuthLayout } from "../components/layout/AuthLayout";
import { GoogleSignInButton } from "../components/GoogleSignInButton";
import { Lock, Mail } from 'lucide-react';
import { isActiveSessionConflict, isNetworkFailure } from '../lib/authRecovery';
import { clearOAuthState } from '../lib/appwrite';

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
    const oauthFailed = params.get("oauth") === "failed";

    if (oauthFailed) {
      clearOAuthState();
      setError("Google sign-in was cancelled or could not be completed. Please try again.");
    }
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
    <AuthLayout
      title="Sign in"
      description="Access your courses, notes and progress."
      footer={(
        <p>
          New to Euno?{' '}
          <NavLink to="/register" className="auth-link">Create an account</NavLink>
        </p>
      )}
    >
      <GoogleSignInButton returnTo={returnTo} />

      <form onSubmit={handleSubmit} className="auth-form">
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
    </AuthLayout>
  );
}
