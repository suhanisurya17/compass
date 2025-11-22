import React from 'react';

function CompassState({ state, transcription }) {
  const getImageSrc = () => {
    switch (state) {
      case 'listening':
        return './images/compass.png';
      case 'thinking':
        return './images/compassthinking.gif';
      default:
        return './images/compass.png';
    }
  };

  const getTitle = () => {
    switch (state) {
      case 'listening':
        return 'Compass is listening...';
      case 'thinking':
        return 'Compass is thinking...';
      default:
        return 'Compass';
    }
  };

  const getSubtitle = () => {
    switch (state) {
      case 'listening':
        return 'Say your command now';
      case 'thinking':
        return transcription ? `Processing: "${transcription}"` : 'Generating your tutorial...';
      default:
        return '';
    }
  };

  return (
    <div className={`compass-state-container ${state}`}>
      <div className="compass-image-container">
        <img
          src={getImageSrc()}
          alt="Compass"
          className={`compass-image ${state}`}
        />
      </div>
      <div className="compass-text">
        <h1 className="compass-title">{getTitle()}</h1>
        <p className="compass-subtitle">{getSubtitle()}</p>
      </div>
    </div>
  );
}

export default CompassState;