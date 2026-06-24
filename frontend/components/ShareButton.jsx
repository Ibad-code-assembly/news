import React, { useState, useRef, useEffect } from 'react';
import Toast from './Toast';
import {
  copyArticleLink,
  shareToTwitter,
  shareViaWebShare,
  getAvailableShareOptions
} from '../utils/shareUtils';
import './ShareButton.css';

/**
 * ShareButton Component
 *
 * Provides sharing options for news articles:
 * - Copy link to clipboard
 * - Share via Web Share API (mobile)
 * - Share to Twitter/X
 */
const ShareButton = ({ title, url }) => {
  const [isOpen, setIsOpen] = useState(false);
  const [toast, setToast] = useState(null);
  const [availableOptions, setAvailableOptions] = useState({});
  const menuRef = useRef(null);

  useEffect(() => {
    setAvailableOptions(getAvailableShareOptions());
  }, []);

  // Close menu when clicking outside
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (menuRef.current && !menuRef.current.contains(event.target)) {
        setIsOpen(false);
      }
    };

    if (isOpen) {
      document.addEventListener('mousedown', handleClickOutside);
      return () => {
        document.removeEventListener('mousedown', handleClickOutside);
      };
    }
  }, [isOpen]);

  const handleCopyLink = async () => {
    const success = await copyArticleLink(title, url);
    if (success) {
      setToast({
        message: 'Link copied!',
        type: 'success'
      });
    } else {
      setToast({
        message: 'Failed to copy link',
        type: 'error'
      });
    }
    setIsOpen(false);
  };

  const handleWebShare = async () => {
    const success = await shareViaWebShare(title, url);
    if (success) {
      setToast({
        message: 'Shared successfully!',
        type: 'success'
      });
    }
    setIsOpen(false);
  };

  const handleTwitterShare = () => {
    shareToTwitter(title, url);
    setToast({
      message: 'Opening Twitter...',
      type: 'info'
    });
    setIsOpen(false);
  };

  const hasShareOptions = Object.values(availableOptions).some(v => v);

  if (!hasShareOptions) {
    return null;
  }

  return (
    <div className="share-button-container" ref={menuRef}>
      <button
        className="share-button"
        onClick={() => setIsOpen(!isOpen)}
        title="Share this article"
        aria-label="Share article"
        aria-expanded={isOpen}
      >
        <span className="share-icon">↗</span>
        Share
      </button>

      {isOpen && (
        <div className="share-menu">
          {availableOptions.copyToClipboard && (
            <button
              className="share-option"
              onClick={handleCopyLink}
              title="Copy link to clipboard"
            >
              <span className="share-option-icon">📋</span>
              <span>Copy Link</span>
            </button>
          )}

          {availableOptions.webShare && (
            <button
              className="share-option"
              onClick={handleWebShare}
              title="Share using native share dialog"
            >
              <span className="share-option-icon">📤</span>
              <span>Share</span>
            </button>
          )}

          {availableOptions.twitter && (
            <button
              className="share-option"
              onClick={handleTwitterShare}
              title="Share to Twitter/X"
            >
              <span className="share-option-icon">𝕏</span>
              <span>Twitter/X</span>
            </button>
          )}
        </div>
      )}

      {toast && (
        <Toast
          message={toast.message}
          type={toast.type}
          duration={3000}
          onClose={() => setToast(null)}
        />
      )}
    </div>
  );
};

export default ShareButton;
