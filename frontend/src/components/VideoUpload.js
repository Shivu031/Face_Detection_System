import React, { useState } from "react";
import axios from "axios";

function VideoUpload({ setFilename }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const uploadVideo = async () => {
    if (!file) {
      alert("Please select a video");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true); // loader start

      const res = await axios.post(
        "http://127.0.0.1:8000/upload",
        formData
      );

      setFilename(res.data.filename);
      alert("Upload Successful");
    } catch (error) {
      console.log(error);
      alert("Upload Failed");
    } finally {
      setLoading(false); // loader stop
    }
  };

  return (
    <div>
      <h2>Upload Video</h2>

      <input
        type="file"
        accept="video/*"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <br /><br />

      <button onClick={uploadVideo} disabled={loading}>
        {loading ? "Processing..." : "Upload"}
      </button>

      {loading && (
        <div style={{ marginTop: "20px" }}>
          <h3>Please wait... Video is being processed ⏳</h3>
        </div>
      )}
    </div>
  );
}

export default VideoUpload;