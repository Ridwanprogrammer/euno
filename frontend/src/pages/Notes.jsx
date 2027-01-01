import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { getAllTopics } from "../lib/eunoData";
import { useAuth } from "../stores/authStore";
import { PageLoading } from "../components/ui/LoadingState";
import { ChevronRight, Search, FileText, BookOpen } from "lucide-react";

function firstParagraph(markdown = "") {
  const text = markdown
    .replace(/^#+\s*/gm, "")
    .replace(/\*\*/g, "")
    .split(/\n\s*\n/)
    .map((p) => p.trim())
    .find((p) => p && !p.startsWith(">"));
  return text ? `${text.slice(0, 180)}${text.length > 180 ? "…" : ""}` : "";
}

export function Notes() {
  const { user } = useAuth();
  const [search, setSearch] = useState("");
  const [selectedCourse, setSelectedCourse] = useState("all");

  const { data: notes = [], isLoading } = useQuery({
    queryKey: ["notes-topic-list"],
    queryFn: async () => {
      const topics = await getAllTopics(user?.$id);
      return topics.map((topic) => {
        const markdown = topic.notes || "";
        return {
          id: topic.topic_id || topic.id,
          title: topic.title,
          course: topic.course_code,
          courseTitle: topic.course?.title || "",
          readTime: topic.estimated_read_time || 1,
          markdown,
          snippet: firstParagraph(markdown),
        };
      });
    },
  });

  const courseFilters = useMemo(() => {
    const map = new Map();
    notes.forEach((n) => map.set(n.course, (map.get(n.course) || 0) + 1));
    return Array.from(map.entries()).sort((a, b) => a[0].localeCompare(b[0]));
  }, [notes]);

  const filtered = useMemo(
    () =>
      notes.filter((n) => {
        const courseMatches =
          selectedCourse === "all" || n.course === selectedCourse;
        const q = search.trim().toLowerCase();
        return (
          courseMatches &&
          (!q ||
            n.title.toLowerCase().includes(q) ||
            (n.course || "").toLowerCase().includes(q) ||
            n.snippet.toLowerCase().includes(q))
        );
      }),
    [notes, selectedCourse, search],
  );

  if (isLoading) {
    return <PageLoading label="Gathering your notes…" />;
  }

  return (
    <div className="sf-notes-page">
      {/* Hero */}
      {/* <div className="sf-notes-hero">
        <div className="sf-notes-hero-icon" aria-hidden="true">
          <FileText size={40} />
        </div>
        <div>
          <h1>Notes</h1>
          <p>Save, organise and revise your study notes.</p>
        </div>
      </div> */}

      <div className="sf-notes-workspace">
        {/* Left: Your Notes Library */}
        <aside className="sf-notes-library">
          <div className="sf-notes-library-header">
            <h2>Your Notes Library</h2>
            <Link to="/courses" className="sf-notes-new-btn">
              <BookOpen size={18} className="sf-chat-icon" aria-hidden="true" />{" "}
              Browse topics
            </Link>
          </div>

          <div className="sf-notes-library-search">
            <Search size={16} aria-hidden="true" />
            <input
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search your notes…"
              aria-label="Search notes"
            />
          </div>

          <label className="sf-notes-course-filter">
            <span>Filter by course</span>
            <select
              value={selectedCourse}
              onChange={(event) => setSelectedCourse(event.target.value)}
            >
              <option value="all">All courses ({notes.length})</option>
              {courseFilters.map(([course, count]) => (
                <option key={course} value={course}>
                  {course} ({count})
                </option>
              ))}
            </select>
          </label>
        </aside>

        <section className="sf-notes-index" aria-label="Notes list">
          <div className="sf-notes-index-header">
            <div>
              <h2>
                {selectedCourse === "all"
                  ? "All notes"
                  : `${selectedCourse} notes`}
              </h2>
              <p>Select a note to open its full-page reader.</p>
            </div>
            <span>
              {filtered.length} {filtered.length === 1 ? "note" : "notes"}
            </span>
          </div>
          {filtered.length === 0 ? (
            <div className="sf-empty-state">
              <FileText size={40} aria-hidden="true" />
              <h3>No notes found</h3>
              <p>Try another search or choose a different course.</p>
            </div>
          ) : (
            <div className="sf-notes-index-list">
              {filtered.map((note) => (
                <Link
                  key={note.id}
                  to={`/courses/${note.course}/topics/${note.id}/notes`}
                  className="sf-notes-index-card"
                >
                  <span className="sf-notes-index-icon" aria-hidden="true">
                    <BookOpen size={18} />
                  </span>
                  <span className="sf-notes-index-copy">
                    <span className="sf-notes-index-course">
                      {note.course}
                      {note.courseTitle ? ` · ${note.courseTitle}` : ""}
                    </span>
                    <strong>{note.title}</strong>
                    <span className="sf-notes-index-snippet">
                      {note.snippet ||
                        "Open this topic to read its structured notes."}
                    </span>
                  </span>
                  <span className="sf-notes-index-meta">
                    {note.readTime} min{" "}
                    <ChevronRight size={16} aria-hidden="true" />
                  </span>
                </Link>
              ))}
            </div>
          )}
        </section>
      </div>
    </div>
  );
}

export default Notes;
