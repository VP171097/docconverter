import { useState } from 'react'
import './App.css'

function App() {
  const [file, setFile] = useState(null);
  const [uploadProgress, setUploadProgress] = useState(0);

  const handleDrop = (e) => {
    e.preventDefault();
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      setFile(e.dataTransfer.files[0]);
    }
  };

  const handleUpload = () => {
    if (!file) return;
    const form = new FormData();
    form.append('file', file);
    const xhr = new XMLHttpRequest();
    xhr.open('POST', '/convert/pdf-to-word');
    xhr.upload.onprogress = (event) => {
      if (event.lengthComputable) {
        setUploadProgress((event.loaded / event.total) * 100);
      }
    };
    xhr.onload = () => {
      if (xhr.status === 200) {
        const blob = new Blob([xhr.response], { type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' });
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = file.name.replace(/\.pdf$/, '.docx');
        a.click();
        window.URL.revokeObjectURL(url);
      } else {
        alert('Upload failed');
      }
    };
    xhr.responseType = 'arraybuffer';
    xhr.send(form);
  };

  return (
    <div className="app">
      <h1>React Frontend</h1>
      <div
        className="dropzone"
        onDrop={handleDrop}
        onDragOver={(e) => e.preventDefault()}
      >
        {file ? file.name : 'Drag & drop a PDF here, or click to select'}
        <input
          type="file"
          accept=".pdf"
          onChange={(e) => setFile(e.target.files[0])}
          style={{ display: 'none' }}
        />
      </div>
      {file && (
        <>
          <button onClick={handleUpload}>Upload & convert</button>
          <div>Progress: {uploadProgress.toFixed(1)}%</div>
        </>
      )}
    </div>
  )
}

export default App
