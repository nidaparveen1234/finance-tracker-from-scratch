const totl_exp=document.querySelector("#total-exp")
totl_exp.textContent = total

const totl_trans = document.querySelector("#total-trans")
totl_trans.textContent = "y"

let total = 0
let transactionCount=0
const form = document.querySelector(".submit-form")
form.addEventListener("submit",function(event){
    event.preventDefault();
    const exp=nameInput.value;
    const cat=catInput.value;
    const date=dateInput.value
    total = total+exp
    transactionCount=1
})