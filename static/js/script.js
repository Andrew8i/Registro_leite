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
const form = document.querySelector('#form');

form.addEventListener('submit',function(e){
    e.preventDefault();
    const data = document.querySelector('#data').value;

       const regex = /^\d{4}\/(0[1-9]|1[0-2])$/;

    if (!regex.test(data)) {
        alert("Formato inválido! Use: YYYY/MM");
        return; 
    } else {
        this.submit();
    }
})

