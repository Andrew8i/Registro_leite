// const openBtn = document.getElementById('openModal')
// const closeBtn = document.getElementById('closeModal')


// openBtn.addEventListener("click", ()=> {modal.classList.add("open")});


// closeBtn.addEventListener("click", ()=> {modal.classList.remove("open")});

const modal= document
    .querySelector('dialog');
    
function openModal(){
    modal.showModal();
}
function closeModal(){
    modal.close();
}