import React, { useState } from "react";
import ROIData from "./components/ROIData";
import VideoPlayer from "./components/VideoPlayer";
import VideoUpload from "./components/VideoUpload";
function App() {
  const [filename, setFilename] = useState("");

  return (
    <div style={{ padding: "30px" }}>
      <h1>Face Detection System</h1>

      <VideoUpload setFilename={setFilename} />

      {filename && (
        <>
          <VideoPlayer filename={filename} />
          <ROIData />
        </>
      )}
    </div>
  );
}

export default App;