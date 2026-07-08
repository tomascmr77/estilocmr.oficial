//==========================================
// MENÚ RESPONSIVE
//==========================================

const menuBtn = document.getElementById("menuBtn");
const menu = document.getElementById("menu");

if(menuBtn){

menuBtn.addEventListener("click",()=>{

menu.classList.toggle("active");

});

}

//==========================================
// CERRAR MENÚ
//==========================================

document.querySelectorAll("#menu a").forEach(link=>{

link.addEventListener("click",()=>{

menu.classList.remove("active");

});

});

//==========================================
// SCROLL SUAVE
//==========================================

document.querySelectorAll('a[href^="#"]').forEach(ancla=>{

ancla.addEventListener("click",function(e){

const destino=document.querySelector(this.getAttribute("href"));

if(destino){

e.preventDefault();

destino.scrollIntoView({

behavior:"smooth"

});

}

});

});

//==========================================
// BOTÓN VOLVER ARRIBA
//==========================================

const btn=document.createElement("button");

btn.innerHTML="↑";

btn.id="subir";

document.body.appendChild(btn);

window.addEventListener("scroll",()=>{

if(window.scrollY>300){

btn.classList.add("mostrar");

}else{

btn.classList.remove("mostrar");

}

});

btn.onclick=()=>{

window.scrollTo({

top:0,

behavior:"smooth"

});

};

//==========================================
// HEADER
//==========================================

const header=document.querySelector("header");

window.addEventListener("scroll",()=>{

if(window.scrollY>30){

header.style.boxShadow="0 10px 30px rgba(0,0,0,.15)";

}else{

header.style.boxShadow="0 3px 20px rgba(0,0,0,.08)";

}

});

//==========================================
// WHATSAPP
//==========================================

document.querySelectorAll(".comprar").forEach(btn=>{

btn.addEventListener("click",()=>{

const producto=btn.dataset.producto;

const precio=btn.dataset.precio;

let talle="";

const select=btn.parentElement.querySelector("select");

if(select){

talle=select.value;

}

const mensaje=

`Hola! Quiero consultar por:

🛍 ${producto}

📏 Talle: ${talle}

💰 Precio: ${precio}

¿Hay stock?`;

window.open(

"https://wa.me/5491125571206?text="+encodeURIComponent(mensaje),

"_blank"

);

});

});
document.querySelectorAll(".producto img").forEach(img=>{

img.addEventListener("click",()=>{

window.open(img.src,"_blank");

});

});