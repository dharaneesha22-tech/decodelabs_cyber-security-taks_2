// ================= COPY BUTTON =================

function copyText(){

    let text =
    document.getElementById("outputText").innerText;

    navigator.clipboard.writeText(text);

    alert("OUTPUT COPIED");

}

// ================= MATRIX EFFECT =================

const canvas =
document.getElementById("matrix");

const ctx =
canvas.getContext("2d");

canvas.width =
window.innerWidth;

canvas.height =
window.innerHeight;

let letters =
"01ABCDEFGHIJKLMNOPQRSTUVWXYZ";

letters =
letters.split("");

let fontSize = 14;

let columns =
canvas.width / fontSize;

let drops = [];

for(let x = 0; x < columns; x++){

    drops[x] = 1;

}

function draw(){

    ctx.fillStyle =
    "rgba(0,0,0,0.05)";

    ctx.fillRect(
        0,
        0,
        canvas.width,
        canvas.height
    );

    ctx.fillStyle = "#00ff99";

    ctx.font =
    fontSize + "px monospace";

    for(let i = 0; i < drops.length; i++){

        let text =
        letters[
        Math.floor(
        Math.random()*letters.length
        )];

        ctx.fillText(
            text,
            i*fontSize,
            drops[i]*fontSize
        );

        if(
        drops[i]*fontSize >
        canvas.height
        &&
        Math.random() > 0.975
        ){

            drops[i] = 0;

        }

        drops[i]++;

    }

}

setInterval(draw, 33);