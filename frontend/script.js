async function sendMessage(){

let message = document.getElementById("message").value

let chatbox = document.getElementById("chatbox")

chatbox.innerHTML += "<p><b>You:</b> "+message+"</p>"

let res = await fetch("/chat",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
message:message
})

})

let data = await res.json()

chatbox.innerHTML += "<p><b>Bot:</b> "+data.response+"</p>"

document.getElementById("message").value=""

}