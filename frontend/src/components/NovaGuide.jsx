import { useEffect, useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import {
  X,
  Compass,
  BookOpen,
  FileText,
  MessageSquare,
  ChevronRight,
  ChevronLeft,
  Check,
  Sparkles,
} from "lucide-react";

const STORAGE_KEY = "euno_nova_onboarded_v1";

const TOUR_STEPS = [
  {
    id: "welcome",
    title: "Meet Nova",
    body: "I'm your study guide and AI tutor inside Euno. Click my beacon on any page for quick directions or to open our chat.",
    ctaLabel: "Open Courses",
    ctaTo: "/courses",
    icon: Compass,
  },
  {
    id: "learn",
    title: "Learn first, Notes second",
    body: "Start each topic in Guided Learn to build understanding step by step. Use Notes as your clean reference whenever you revise.",
    ctaLabel: "Browse Notes",
    ctaTo: "/notes",
    icon: BookOpen,
  },
  {
    id: "tools",
    title: "Fast lookup tools",
    body: "Press Ctrl+K anywhere to jump to a topic, check the Glossary for formal definitions, or review your Progress.",
    ctaLabel: "Open Glossary",
    ctaTo: "/glossary",
    icon: FileText,
  },
  {
    id: "chat",
    title: "Ask Nova anytime",
    body: "Stuck on a proof, code trace, or exam problem? Switch to Nova Chat for course-aware explanations, quizzes, and flashcards.",
    ctaLabel: "Chat with Nova",
    ctaTo: "/chat",
    icon: MessageSquare,
  },
];

const ROUTE_TIPS = [
  {
    match: /^\/dashboard/,
    label: "Dashboard",
    tip: "Pick up a course below or press Ctrl+K to jump straight into any topic.",
  },
  {
    match: /^\/courses\/[^/]+\/topics\/[^/]+\/learn/,
    label: "Guided Learn",
    tip: "Work through each prompt carefully—even right answers include reasoning you can check.",
  },
  {
    match: /^\/courses\/[^/]+\/topics\/[^/]+\/notes/,
    label: "Topic Notes",
    tip: "Need an analogy or extra practice problem from this note? Ask me in Chat.",
  },
  {
    match: /^\/courses\/[^/]+/,
    label: "Course View",
    tip: "Open a topic in Guided Learn first when available, then revisit Notes for revision.",
  },
  {
    match: /^\/courses/,
    label: "Courses",
    tip: "Open any course to inspect its topics, or use Add courses to pick more from the catalog.",
  },
  {
    match: /^\/notes/,
    label: "Notes Library",
    tip: "Search across all topic notes or filter by course folder on the left.",
  },
  {
    match: /^\/glossary/,
    label: "Glossary",
    tip: "Filter by category to quickly verify formal definitions and worked examples.",
  },
  {
    match: /^\/progress/,
    label: "Progress",
    tip: "Track completed topics and bookmarks across all your courses.",
  },
  {
    match: /^\/profile/,
    label: "Profile",
    tip: "Add a profile picture, update your discipline and level, or add your university.",
  },
  {
    match: /^\/settings/,
    label: "Settings",
    tip: "Open your profile or sign out here. Need help? Visit Help anytime.",
  },
  {
    match: /^\/help/,
    label: "Help",
    tip: "Use these guides or jump into Nova Chat whenever you want an explanation.",
  },
];

/**
 * Nova — Euno's non-living geometric object mascot (study beacon echoing
 * the blue cap/book and emerald checkmark mark). Always crisp at any size.
 */
export function NovaAvatar({ size = 32, className = "", alt = "Nova" }) {
  const [fallback, setFallback] = useState(false);

  return (
    <img
      src={fallback ? "/icons/nova-mascot.svg" : "/icons/nova-mascot.png"}
      alt={alt}
      width={size}
      height={size}
      className={`sf-nova-img ${className}`}
      draggable={false}
      onError={() => setFallback(true)}
    />
  );
}

export function NovaGuide() {
  const location = useLocation();
  const navigate = useNavigate();
  const [open, setOpen] = useState(false);
  const [mode, setMode] = useState("guide"); // 'guide' | 'tour'
  const [stepIdx, setStepIdx] = useState(0);
  const [isNewUser, setIsNewUser] = useState(() => {
    try {
      return localStorage.getItem(STORAGE_KEY) !== "1";
    } catch {
      return false;
    }
  });
  const [nudgeVisible, setNudgeVisible] = useState(false);

  useEffect(() => {
    if (!isNewUser || location.pathname !== "/dashboard") {
      setNudgeVisible(false);
      return;
    }
    const t = setTimeout(() => setNudgeVisible(true), 900);
    return () => clearTimeout(t);
  }, [isNewUser, location.pathname]);

  const routeInfo =
    ROUTE_TIPS.find((r) => r.match.test(location.pathname)) || {
      label: "Euno",
      tip: "Explore your courses, revise from Notes, or open Nova Chat anytime.",
    };

  const handleDismissTour = () => {
    try {
      localStorage.setItem(STORAGE_KEY, "1");
    } catch {
      /* ignore storage errors */
    }
    setIsNewUser(false);
    setNudgeVisible(false);
    setMode("guide");
    setOpen(false);
  };

  const handleToggle = () => {
    setNudgeVisible(false);
    if (!open && isNewUser) {
      setMode("tour");
      setStepIdx(0);
    } else if (!open) {
      setMode("guide");
    }
    setOpen((v) => !v);
  };

  const go = (to) => {
    setOpen(false);
    navigate(to);
  };

  const step = TOUR_STEPS[stepIdx];
  const StepIcon = step.icon;

  return (
    <div className="sf-nova-root" aria-live="polite">
      {open && (
        <section
          className="sf-nova-panel"
          role="dialog"
          aria-label="Nova study guide"
        >
          <header className="sf-nova-panel-header">
            <div className="sf-nova-panel-brand">
              <div className="sf-nova-panel-icon">
                <NovaAvatar size={30} alt="" />
              </div>
              <div>
                <h2 className="sf-nova-panel-title">Nova</h2>
                <span className="sf-nova-panel-sub">
                  {mode === "tour"
                    ? `Quick guide · ${stepIdx + 1} of ${TOUR_STEPS.length}`
                    : `On ${routeInfo.label}`}
                </span>
              </div>
            </div>
            <button
              type="button"
              className="sf-nova-close"
              onClick={() => setOpen(false)}
              aria-label="Close Nova guide"
            >
              <X size={16} />
            </button>
          </header>

          {mode === "tour" ? (
            <div className="sf-nova-panel-body">
              <div className="sf-nova-step-card">
                <div className="sf-nova-step-icon" aria-hidden="true">
                  <StepIcon size={18} />
                </div>
                <div>
                  <h3 className="sf-nova-step-title">{step.title}</h3>
                  <p className="sf-nova-step-text">{step.body}</p>
                </div>
              </div>

              <div className="sf-nova-dots" aria-hidden="true">
                {TOUR_STEPS.map((s, i) => (
                  <span
                    key={s.id}
                    className={`sf-nova-dot ${i === stepIdx ? "is-active" : ""}`}
                  />
                ))}
              </div>

              <div className="sf-nova-tour-actions">
                <button
                  type="button"
                  className="sf-nova-link-btn"
                  onClick={handleDismissTour}
                >
                  Skip tour
                </button>
                <div className="sf-nova-nav-btns">
                  {stepIdx > 0 && (
                    <button
                      type="button"
                      className="sf-nova-btn sf-nova-btn--ghost"
                      onClick={() => setStepIdx((i) => i - 1)}
                    >
                      <ChevronLeft size={15} />
                      <span>Back</span>
                    </button>
                  )}
                  {stepIdx < TOUR_STEPS.length - 1 ? (
                    <button
                      type="button"
                      className="sf-nova-btn sf-nova-btn--primary"
                      onClick={() => setStepIdx((i) => i + 1)}
                    >
                      <span>Next</span>
                      <ChevronRight size={15} />
                    </button>
                  ) : (
                    <button
                      type="button"
                      className="sf-nova-btn sf-nova-btn--emerald"
                      onClick={handleDismissTour}
                    >
                      <Check size={15} />
                      <span>Done</span>
                    </button>
                  )}
                </div>
              </div>

              <button
                type="button"
                className="sf-nova-shortcut-row"
                onClick={() => go(step.ctaTo)}
              >
                <span>{step.ctaLabel}</span>
                <ChevronRight size={14} />
              </button>
            </div>
          ) : (
            <div className="sf-nova-panel-body">
              <p className="sf-nova-tip">{routeInfo.tip}</p>

              <div className="sf-nova-quick-grid">
                <button type="button" onClick={() => go("/courses")}>
                  <BookOpen size={15} />
                  <span>Courses</span>
                </button>
                <button type="button" onClick={() => go("/notes")}>
                  <FileText size={15} />
                  <span>Notes</span>
                </button>
                <button type="button" onClick={() => go("/glossary")}>
                  <Compass size={15} />
                  <span>Glossary</span>
                </button>
                <button
                  type="button"
                  onClick={() => {
                    setMode("tour");
                    setStepIdx(0);
                  }}
                >
                  <Sparkles size={15} />
                  <span>Quick tour</span>
                </button>
              </div>

              <button
                type="button"
                className="sf-nova-chat-cta"
                onClick={() => go("/chat")}
              >
                <MessageSquare size={15} />
                <span>Ask Nova in Chat</span>
                <ChevronRight size={14} className="sf-nova-cta-arrow" />
              </button>
            </div>
          )}
        </section>
      )}

      <div className="sf-nova-fab-row">
        {nudgeVisible && !open && (
          <button
            type="button"
            className="sf-nova-nudge"
            onClick={handleToggle}
          >
            <span>New here? Take a quick tour with Nova</span>
          </button>
        )}
        <button
          type="button"
          className={`sf-nova-fab ${open ? "is-open" : ""} ${
            isNewUser && !open ? "is-pulsing" : ""
          }`}
          onClick={handleToggle}
          aria-expanded={open}
          aria-label={open ? "Close Nova guide" : "Open Nova guide"}
          title="Nova — Study Guide & AI Tutor"
        >
          {open ? (
            <X size={20} />
          ) : (
            <NovaAvatar size={36} alt="Nova" />
          )}
          {!open && <span className="sf-nova-status-dot" aria-hidden="true" />}
        </button>
      </div>
    </div>
  );
}

export default NovaGuide;
