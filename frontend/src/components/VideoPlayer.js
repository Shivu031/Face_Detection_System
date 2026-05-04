import React from "react";

function VideoPlayer({ filename }) {
  const videoUrl = `http://127.0.0.1:8000/video/${filename}`;

  return (
    <div style={{ marginTop: "30px" }}>
      <h2>Processed Video</h2>

      <video width="700" controls>
        <source src={videoUrl} type="video/mp4" />
        Your browser does not support video.
      </video>
    </div>
  );
}

export default VideoPlayer;