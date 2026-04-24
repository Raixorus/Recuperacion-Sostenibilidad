const mensajes = [
  "¡Hola! 👋",
  "Sigue aprendiendo 💡",
  "JavaScript es genial 😎",
  "¡Buen trabajo! 🎉"
];

const boton = document.getElementById("btn");
const mensaje = document.getElementById("mensaje");

boton.addEventListener("click", () => {
  const random = Math.floor(Math.random() * mensajes.length);
  mensaje.textContent = mensajes[random];
});
