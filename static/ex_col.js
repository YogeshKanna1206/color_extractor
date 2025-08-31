const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('imgFile');
const fileName = document.getElementById('fileName');

dropZone.addEventListener("click",()=>fileInput.click());

fileInput.addEventListener("change", () => {
    if (fileInput.files.length > 0) {
        fileName.textContent = `Selected file: ${fileInput.files[0].name}`;
    }
});

dropZone.addEventListener("dragover",(e)=>{
  e.preventDefault();
  dropZone.style.backgroundColor='#f0f0f0';
})

dropZone.addEventListener("dragleave",(e)=>{
  e.preventDefault();
  dropZone.style.backgroundColor='';
})

dropZone.addEventListener("drop",(e)=>{
  e.preventDefault();
  dropZone.style.backgroundColor='';
  fileInput.files = e.dataTransfer.files;
  fileName.textContent = `Selected file : ${fileInput.files[0].name}`;
})