import React, { useEffect, useState } from "react";
import axios from "axios";

function ROIData() {
  const [roiData, setRoiData] = useState([]);

  useEffect(() => {
    fetchROI();
  }, []);

  const fetchROI = async () => {
    try {
      const res = await axios.get(
        "http://127.0.0.1:8000/roi"
      );
      setRoiData(res.data);
    } catch (error) {
      console.log(error);
    }
  };

  return (
    <div style={{ marginTop: "30px" }}>
      <h2>ROI Data</h2>

      {roiData.map((item) => (
        <div key={item.id}>
          <p>
            Frame: {item.frame_id}
            <br />
            X: {item.x}
            <br />
            Y: {item.y}
            <br />
            Width: {item.width}
            <br />
            Height: {item.height}
          </p>
          <hr />
        </div>
      ))}
    </div>
  );
}

export default ROIData;