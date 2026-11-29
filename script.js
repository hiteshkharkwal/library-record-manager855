let books = JSON.parse(localStorage.getItem("books")) || [];

function saveBooks() {
    localStorage.setItem("books", JSON.stringify(books));
}

function showMessage(text, type = "success") {
    const toast = document.getElementById("toastMessage");
    toast.textContent = text;
    toast.className = `toast ${type}`;
    clearTimeout(window.toastTimer);
    window.toastTimer = setTimeout(() => {
        toast.textContent = "";
        toast.className = "toast";
    }, 3000);
}

function escapeHtml(value) {
    const div = document.createElement("div");
    div.textContent = value;
    return div.innerHTML;
}

function updateStats() {
    const total = books.length;
    const issued = books.filter(book => book.status === "Issued").length;
    const available = total - issued;

    document.getElementById("totalCount").textContent = total;
    document.getElementById("availableCount").textContent = available;
    document.getElementById("issuedCount").textContent = issued;
}

function addBook(event) {
    if (event) event.preventDefault();

    const bookId = document.getElementById("bookId").value.trim();
    const bookName = document.getElementById("bookName").value.trim();
    const author = document.getElementById("author").value.trim();

    if (!bookId || !bookName || !author) {
        showMessage("Please fill in all fields.", "error");
        return;
    }

    const existingBook = books.find(
        book => book.id.toLowerCase() === bookId.toLowerCase()
    );

    if (existingBook) {
        showMessage(`Book ID "${bookId}" already exists.`, "error");
        return;
    }

    books.push({
        id: bookId,
        name: bookName,
        author: author,
        status: "Available"
    });

    saveBooks();
    filterAndDisplayBooks();

    document.getElementById("bookId").value = "";
    document.getElementById("bookName").value = "";
    document.getElementById("author").value = "";

    showMessage(`Book "${bookName}" added successfully!`, "success");
}

function displayBooks(bookArray = books) {
    const bookList = document.getElementById("bookList");
    updateStats();
    bookList.innerHTML = "";

    if (bookArray.length === 0) {
        bookList.innerHTML = `
            <tr>
                <td colspan="5" class="empty-state">No matching book records found.</td>
            </tr>
        `;
        return;
    }

    bookArray.forEach(book => {
        const row = document.createElement("tr");
        const isAvailable = book.status === "Available";

        row.innerHTML = `
            <td><strong>${escapeHtml(book.id)}</strong></td>
            <td>${escapeHtml(book.name)}</td>
            <td>${escapeHtml(book.author)}</td>
            <td>
                <span class="badge ${isAvailable ? "badge-available" : "badge-issued"}">
                    ${escapeHtml(book.status)}
                </span>
            </td>
            <td>
                <button
                    class="btn btn-sm ${isAvailable ? "btn-issue" : "btn-return"}"
                    onclick="toggleBookStatus('${escapeHtml(book.id)}')"
                >
                    ${isAvailable ? "Issue" : "Return"}
                </button>
                <button
                    class="btn btn-sm btn-delete"
                    onclick="deleteBook('${escapeHtml(book.id)}')"
                >
                    Delete
                </button>
            </td>
        `;

        bookList.appendChild(row);
    });
}

function filterAndDisplayBooks() {
    const searchValue = document.getElementById("searchBook").value.trim().toLowerCase();
    const statusValue = document.getElementById("statusFilter").value;

    const filteredBooks = books.filter(book => {
        const matchesQuery =
            book.name.toLowerCase().includes(searchValue) ||
            book.id.toLowerCase().includes(searchValue) ||
            book.author.toLowerCase().includes(searchValue);

        const matchesStatus =
            statusValue === "All" || book.status === statusValue;

        return matchesQuery && matchesStatus;
    });

    displayBooks(filteredBooks);
}

function toggleBookStatus(bookId) {
    const book = books.find(b => b.id === bookId);
    if (!book) return;

    if (book.status === "Available") {
        book.status = "Issued";
        showMessage(`"${book.name}" marked as Issued.`, "success");
    } else {
        book.status = "Available";
        showMessage(`"${book.name}" returned and marked Available.`, "success");
    }

    saveBooks();
    filterAndDisplayBooks();
}

function deleteBook(bookId) {
    const book = books.find(b => b.id === bookId);
    if (!book) return;

    const confirmDelete = confirm(`Are you sure you want to delete "${book.name}" (${book.id})?`);
    if (!confirmDelete) return;

    books = books.filter(b => b.id !== bookId);
    saveBooks();
    filterAndDisplayBooks();
    showMessage(`Deleted "${book.name}".`, "success");
}

function loadSampleData() {
    const samples = [
        { id: "B101", name: "Clean Code", author: "Robert C. Martin", status: "Available" },
        { id: "B102", name: "Introduction to Algorithms", author: "Thomas H. Cormen", status: "Issued" },
        { id: "B103", name: "Artificial Intelligence: A Modern Approach", author: "Stuart Russell", status: "Available" },
        { id: "B104", name: "The Pragmatic Programmer", author: "Andrew Hunt", status: "Available" }
    ];

    let addedCount = 0;
    samples.forEach(sample => {
        if (!books.some(b => b.id.toLowerCase() === sample.id.toLowerCase())) {
            books.push(sample);
            addedCount++;
        }
    });

    saveBooks();
    filterAndDisplayBooks();

    if (addedCount > 0) {
        showMessage(`Loaded ${addedCount} sample book(s) for demo!`, "success");
    } else {
        showMessage("Sample books are already loaded.", "error");
    }
}

filterAndDisplayBooks();
