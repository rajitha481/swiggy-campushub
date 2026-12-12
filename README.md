# 🍔 Swiggy CampusHub

### Making Campus Food Ordering Affordable, Faster, and More Social

Swiggy CampusHub is a proposed student-focused food ordering ecosystem designed to solve common challenges faced by college students: high delivery fees on small orders, delays at campus gates, and the difficulty of splitting restaurant bills with friends.

Developed as a concept for **Swiggy Food for Thought 2.0**, CampusHub combines scheduled group deliveries, social dining, and an AI-powered campus food assistant into one integrated experience.

---

## 🚀 The Problem

College students frequently face three major food-ordering challenges:

- **High delivery charges:** Additional fees make small individual orders expensive.
- **Campus delivery delays:** Delivery partners often have to wait at college gates while students travel from hostels to collect orders.
- **Difficult group payments:** Splitting restaurant bills manually creates unnecessary confusion and awkward payment follow-ups.

These challenges affect students, delivery partners, and restaurant businesses.

## 💡 Our Solution: Swiggy CampusHub

CampusHub introduces three connected features.

### 1. 🛵 Swiggy Campus Drop

A scheduled group-delivery system that combines orders from students living in the same campus or hostel area.

**Key features:**
- Scheduled campus delivery windows.
- Designated campus pickup pods.
- Live hostel and student order pools.
- Reduced delivery fees when students join a shared batch.
- OTP-based pickup verification concept.
- More efficient delivery-partner routes.

**Expected benefit:** Lower delivery costs, reduced gate waiting time, and more affordable food ordering for students.

### 2. 🍽️ Dineout Tablemates

A collaborative dining experience that makes ordering and splitting bills easier.

**Key features:**
- QR-based table sessions.
- Shared live restaurant carts.
- Individual item selection.
- Equal or item-wise bill splitting.
- UPI payment flow concept.
- Express pre-ordering for campus-area restaurants.

**Expected benefit:** A smoother group-dining experience and better engagement with Swiggy Dineout.

### 3. 🤖 Swiggy MCP AI Hub

An AI-powered campus food assistant concept that allows students to interact with food-ordering features using natural language.

**Example prompts:**
- "Find midnight food pools near Hostel 4."
- "Help me join a group order."
- "Split our restaurant bill equally."

The prototype demonstrates an MCP-style tool execution interface with example operations such as:

- `get_campus_pools`
- `join_squad_order`
- `calculate_table_split`

The current implementation is a front-end demonstration, not a production MCP backend integration.

---

## 🖥️ Prototype Preview

The interactive prototype includes three main sections:

| Section | Demonstration |
|---|---|
| Campus Drop | Hostel pools, delivery windows, and group-order checkout |
| Dineout Tablemates | Collaborative cart and bill-splitting interactions |
| MCP AI Hub | AI assistant interface and simulated tool execution |

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Application structure |
| Tailwind CSS | Responsive styling and UI design |
| JavaScript | Interactive functionality |
| Lucide Icons | Interface icons |
| Python | Presentation and PDF generation |
| MCP concepts | AI assistant and tool-execution workflow design |

External libraries are loaded through CDN links in the HTML prototype.

## 📂 Project Structure

```text
swiggy-campushub/
│
├── index.html
│
├── presentation_slides.html
│
├── generate_deck.py
├── generate_pdf_deck.py
│
├── swiggy_campus_club_deck.md
├── primary_research_kit.md
├── submission_guide.md
├── video_walkthrough_script.md
│
├── swiggy_food_for_thought_campushub.pdf
└── swiggy_food_for_thought_campushub.pptx
```

### File Descriptions

- `index.html` – Main interactive CampusHub prototype.
- `presentation_slides.html` – Browser-based presentation.
- `generate_deck.py` – Python script for generating the presentation deck.
- `generate_pdf_deck.py` – Python script for generating the PDF presentation.
- `swiggy_campus_club_deck.md` – Business case and solution proposal.
- `primary_research_kit.md` – Student survey and delivery-partner interview templates.
- `submission_guide.md` – Competition submission instructions.
- `video_walkthrough_script.md` – Prototype demonstration script.
- `swiggy_food_for_thought_campushub.pdf` – PDF presentation.
- `swiggy_food_for_thought_campushub.pptx` – PowerPoint presentation.

## ⚙️ How to Run the Prototype

No backend installation is required for the current front-end demonstration.

**Step 1: Clone the repository**

```bash
git clone https://github.com/rajitha481/swiggy-campushub.git
```

**Step 2: Navigate to the project**

```bash
cd swiggy-campushub
```

**Step 3: Open the prototype**

Open `index.html` directly in Google Chrome, Microsoft Edge, or another modern browser.

Alternatively, use the VS Code Live Server extension.

**Step 4: Explore the features**

1. Explore Campus Drop and join a sample hostel order pool.
2. Open Dineout Tablemates and test the shared cart and bill-splitting interactions.
3. Open the Swiggy MCP AI Hub and try the sample prompts.

*Note: The current prototype uses demonstration interactions and sample data. It does not process real food orders or payments.*

## 📊 Business Impact (Proposed)

CampusHub aims to create value for all three stakeholders.

| Stakeholder | Potential Impact |
|---|---|
| Students | Affordable group deliveries and easier bill splitting |
| Delivery Partners | Fewer individual campus trips and less waiting |
| Restaurant Partners | Predictable order batches and increased student engagement |
| Swiggy | Better student retention, order frequency, and delivery efficiency |

The business case includes proposed unit economics, pilot targets, and growth projections. These figures are hypotheses for evaluation and should be validated through real-world pilots before being treated as measured results.

## 🗺️ Future Enhancements

- Real-time backend integration for campus order pools.
- Student verification and college-based authentication.
- Live order tracking and delivery-partner assignment.
- Production MCP server integration.
- Secure UPI payment gateway integration.
- Restaurant onboarding and management dashboard.
- Analytics dashboard for campus ordering patterns.
- Pilot testing with real students and delivery partners.

## 🎯 Project Objective

To explore how technology, AI-assisted experiences, and collaborative delivery models can make food ordering more accessible and efficient for India's college community.

## 👩‍💻 Developed By

**Muppidisetti Rajitha**

Computer Science and Engineering – Data Science

- GitHub: https://github.com/rajitha481
- LinkedIn: https://www.linkedin.com/in/rajitha-muppidisetti

---

⭐ If you find this concept interesting, consider starring the repository!

**Project:** Swiggy CampusHub  
**Created for:** Swiggy Food for Thought 2.0  
**Status:** Interactive Concept Prototype
