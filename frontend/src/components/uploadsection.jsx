function UploadSection({
  handleFileChange,
  uploadFile,
  loading
}) {

  return (

    <div className="upload-section">

      <input
        type="file"
        onChange={handleFileChange}
      />

      <button
        onClick={uploadFile}
        disabled={loading}
        className="button"
      >
        Upload
      </button>


    </div>

  )

}

export default UploadSection