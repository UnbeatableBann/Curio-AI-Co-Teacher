import React from 'react';
import { useNavigate } from 'react-router-dom';
import UploadInterface from './UploadInterface';
import './NonAutonomousSection.css';

const NonAutonomousSection = () => {
  const navigate = useNavigate();

  const handlePPTGenerator = () => {
    navigate('/ppt-generator');
  };

  const handleBrainstorm = () => {
    alert('Brainstorm feature coming soon!');
  };

  const handleComingSoon = () => {
    alert('This feature is coming soon!');
  };

  return (
    <section className="non-autonomous-section">
      <div className="section-container">
        <h2 className="section-title">Non Autonomous</h2>
        <p className="section-description">
          Upload your documents and explore our AI-powered tools
        </p>

        <div className="content-wrapper">
          <UploadInterface />

          <div className="tools-divider">
            <span>Available Tools</span>
          </div>

          <div className="tools-grid">
            <div className="tool-card" onClick={handlePPTGenerator}>
              <div className="tool-icon">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path
                    d="M14 2H6C5.46957 2 4.96086 2.21071 4.58579 2.58579C4.21071 2.96086 4 3.46957 4 4V20C4 20.5304 4.21071 21.0391 4.58579 21.4142C4.96086 21.7893 5.46957 22 6 22H18C18.5304 22 19.0391 21.7893 19.4142 21.4142C19.7893 21.0391 20 20.5304 20 20V8L14 2Z"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                  <path
                    d="M14 2V8H20"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                  <path
                    d="M16 13H8"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                  <path
                    d="M16 17H8"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                  <path
                    d="M10 9H9H8"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                </svg>
              </div>
              <h3 className="tool-title">PPT Generator</h3>
              <p className="tool-description">
                Generate professional presentations with AI assistance
              </p>
            </div>

            <div className="tool-card" onClick={handleBrainstorm}>
              <div className="tool-icon">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path
                    d="M12 2L2 7L12 12L22 7L12 2Z"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                  <path
                    d="M2 17L12 22L22 17"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                  <path
                    d="M2 12L12 17L22 12"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                </svg>
              </div>
              <h3 className="tool-title">Brainstorm</h3>
              <p className="tool-description">
                Collaborative idea generation and creative thinking
              </p>
            </div>

            <div className="tool-card coming-soon" onClick={handleComingSoon}>
              <div className="tool-icon">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <path
                    d="M12 22C17.5228 22 22 17.5228 22 12C22 6.47715 17.5228 2 12 2C6.47715 2 2 6.47715 2 12C2 17.5228 6.47715 22 12 22Z"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                  <path
                    d="M12 8V12L15 15"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                  />
                </svg>
              </div>
              <h3 className="tool-title">Coming Soon</h3>
              <p className="tool-description">
                Exciting new features on the way
              </p>
              <span className="coming-soon-badge">Soon</span>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default NonAutonomousSection;
