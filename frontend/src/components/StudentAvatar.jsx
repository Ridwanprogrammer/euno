import { useState } from 'react'
import { getAvatarPreviewUrl } from '../lib/studentData'

function getInitials(name) {
  const parts = String(name || '').trim().split(/\s+/).filter(Boolean)
  if (!parts.length) return 'S'
  return parts.slice(0, 2).map((part) => part.charAt(0).toUpperCase()).join('')
}

/**
 * Shows the student's uploaded avatar with an initials fallback.
 * Pass `avatarFileId` directly or a `user` object.
 */
export function StudentAvatar({
  user,
  avatarFileId,
  name,
  size = 64,
  className = '',
  style,
}) {
  const fileId = avatarFileId ?? user?.avatarFileId ?? ''
  const label = name || user?.full_name || user?.username || 'Student'
  const [failedFileId, setFailedFileId] = useState('')
  const failed = Boolean(fileId) && failedFileId === fileId

  const url = fileId && !failed ? getAvatarPreviewUrl(fileId, Math.max(size * 2, 128)) : ''

  if (url) {
    return (
      <img
        src={url}
        alt={`${label} profile picture`}
        className={`sf-avatar-image ${className}`}
        style={{
          display: 'block',
          flexShrink: 0,
          width: size,
          height: size,
          borderRadius: '9999px',
          objectFit: 'cover',
          ...style,
        }}
        onError={() => setFailedFileId(fileId)}
      />
    )
  }

  return (
    <span
      className={`sf-avatar-initials ${className}`}
      style={{
        display: 'inline-grid',
        flexShrink: 0,
        width: size,
        height: size,
        placeItems: 'center',
        borderRadius: '9999px',
        background: 'var(--sf-blue, #1e40af)',
        color: 'var(--sf-on-dark, #ffffff)',
        fontSize: Math.max(10, Math.round(size * 0.36)),
        fontWeight: 800,
        lineHeight: 1,
        letterSpacing: '0.02em',
        userSelect: 'none',
        ...style,
      }}
      aria-hidden="true"
    >
      {getInitials(label)}
    </span>
  )
}

export default StudentAvatar
