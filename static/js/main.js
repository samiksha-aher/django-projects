let cart = 0;

function addCart(book) {
  cart++;

  document.getElementById("cartCount").innerHTML = cart;

  showToast(book + " added to cart");
}

function showToast(msg) {
  let toast = document.getElementById("toast");

  toast.innerHTML = msg;

  toast.classList.add("show");

  setTimeout(() => {
    toast.classList.remove("show");
  }, 2000);
}

function filterPrice() {
  showToast("Price filter applied");
}

function showPassword(id, icon) {
  let password = document.getElementById(id);

  if (password.type === "password") {
    password.type = "text";

    icon.classList.remove("fa-eye-slash");

    icon.classList.add("fa-eye");
  } else {
    password.type = "password";

    icon.classList.remove("fa-eye");

    icon.classList.add("fa-eye-slash");
  }
}

const searchInput = document.getElementById("searchInput");

const suggestions = document.getElementById("suggestions");

if (searchInput) {
  searchInput.addEventListener("keyup", function () {
    let value = this.value;

    if (value.length < 2) {
      suggestions.innerHTML = "";
      return;
    }

    fetch("/search-suggestions/?q=" + value)
      .then((response) => response.json())

      .then((data) => {
        suggestions.innerHTML = "";

        data.results.forEach((item) => {
          let div = document.createElement("div");

          div.className = "suggestion-item";

          div.innerHTML = `

<b>${item.title}</b>

<br>

<span>
${item.author} | ${item.category}
</span>

`;

          div.onclick = function () {
            window.location.href = "/detail/" + item.id + "/";
          };

          suggestions.appendChild(div);
        });
      });
  });
}


document.addEventListener("DOMContentLoaded", function(){


    const form = document.getElementById("checkoutForm");

    const button = document.getElementById("orderButton");


    if(form && button){


        const checkInputs = () => {


            let requiredFields = form.querySelectorAll("[required]");

            let filled = true;


            requiredFields.forEach(field => {


                if(field.value.trim() === ""){

                    filled = false;

                }


            });



            if(filled){


                button.removeAttribute("disabled");

                button.classList.add("active");


            }
            else{


                button.setAttribute("disabled","true");

                button.classList.remove("active");


            }


        };



        form.addEventListener(
            "input",
            checkInputs
        );


        checkInputs();


    }


});