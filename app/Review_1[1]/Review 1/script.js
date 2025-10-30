function validateForm() {
    const name = document.forms["teacherRegistration"]["name"].value;
    const subject = document.forms["teacherRegistration"]["subject"].value;
    const year = document.forms["teacherRegistration"]["year"].value;
    const division = document.forms["teacherRegistration"]["division"].value;
    const elective = document.forms["teacherRegistration"]["elective"].value;
    const isElective = document.querySelector('input[name="extensive"]:checked');

    if (name === "" || subject === "" || year === "" || division === "" || !isElective) {
        alert("All fields must be filled out");
        return false;
    }

    if (isElective.value === "yes" && elective === "") {
        alert("Please select an elective");
        return false;
    }

    return true;
    }

function toggleElectiveDropdown() {
    const yesOption = document.getElementById("yes");
    const electiveContainer = document.getElementById("electiveContainer");

    if (yesOption.checked) {
            electiveContainer.style.display = "block";
        } else {
            electiveContainer.style.display = "none";
        }
    }
