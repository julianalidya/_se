# UniMate — Student Life Dashboard

**Modern Software Engineering · Week 11 · Final Project Plan**

| Student ID | Name | Class |
| --- | --- | --- |
| 111210552 | 林小蓮 (Juliana Lidya) | CSIE, Year 4 |

[Open the UniMate web app](https://unimate.juliana-lidya1.workers.dev/)

## Project overview

UniMate is a web dashboard for university students to organize assignments, study sessions, expenses, and notes. The dashboard gives an overview of open tasks, deadlines, focus time, and spending. Each area also has its own page so users can work with the full list or form when they need more detail.

I chose this project because a typical school day involves several small things that are easy to lose track of. For example, I might need to prepare presentation slides, set aside time to study, remember what to bring to class, and record how much I spent on transport. UniMate puts those activities in the same place so I can check what needs my attention and update it as I go.

## Project goals

- Make upcoming assignments easy to find and give users a quick way to mark them complete.
- Help students set aside time to work using a 25-minute focus timer.
- Let users record everyday expenses in New Taiwan dollars and see how much they have spent.
- Keep notes and records available after a page refresh, with a way to back them up.
- Document the project so someone can open it, try the main features, and understand how the app saves data.

## Current features

| Area | What it does |
| --- | --- |
| Dashboard | Shows open tasks, tasks due soon, today's focus minutes, and the total of recorded expenses. It also shows a preview of upcoming tasks, recent expenses, and a quick note. |
| Tasks | Add tasks with a title, deadline, and category. Edit a task's title or deadline, mark it complete, reopen it, or delete it. Search by title and filter by All, Open, Completed, or Overdue. |
| Focus | Start, pause, resume, or reset a 25-minute timer. The timer shown on the Dashboard and the one on the Focus page share the same countdown. Completing a session adds 25 minutes to today's study total. |
| Expenses | Add an expense with a name, amount, and category. Review all entries, see recent expenses on the Dashboard, or delete an entry to update the total. |
| Notes | Use the quick note on the Dashboard for short reminders and the separate Notes page for longer text. Both save as you type and also have a save button. |
| Backup | Download a dated JSON backup and restore it later. The app checks the backup format and asks for confirmation before replacing current records. |
| Demo data | A fresh browser starts with sample tasks and expenses. The reset button returns the app to that sample data after confirmation. |

## How a student could use UniMate

1. Open **Tasks** and add *Prepare final presentation slides* with tomorrow's deadline and the **University** category.
2. Check the **Dashboard** to see the new assignment in the upcoming list. The **Due Soon** count includes open tasks due within three days and any overdue open tasks.
3. Start a session from the **Focus** page, then pause or resume it as needed. A full session adds 25 minutes to **Study Today**.
4. Open **Expenses** and record *Bus to campus* under **Transport** for **NT$35**. The expense total increases by NT$35.
5. Write *Bring the presentation notes and backup file* in **Notes**. Refresh the page and open **Notes** again to find the saved text.
6. Mark the slides task complete. Check the **Completed** filter and see the open-task count decrease on the Dashboard.
7. Select **Download backup** to keep a copy of the records. Use **Restore backup** when you need to bring those records into another browser.

## Technical structure

| File | Role |
| --- | --- |
| `index.html` | Defines the navigation, Dashboard cards, forms, timer controls, and backup controls. |
| `style.css` | Styles the navigation, cards, forms, task lists, and layouts for different screen sizes. |
| `script.js` | Handles input, task filters, focus timing, expense totals, automatic note saving, and JSON backup and restore. |
| `README.md` | Documents the purpose, setup, current features, and plan for the final submission. |

The dashboard uses HTML, CSS, and vanilla JavaScript. When a user adds or changes a task or expense, JavaScript updates the record, saves it, and redraws the affected views. The Dashboard and the dedicated pages use the same records, so the totals and previews reflect the changes. The focus timer uses an end time to calculate the seconds remaining and adds study minutes once the countdown completes.

### How data is saved

UniMate stores its records as JSON in the browser's `localStorage`. The saved records include tasks, expenses, focus minutes for the current date, the quick note, and the longer note. The focus total starts again at zero on a new day. An active countdown starts over if the page reloads, so it is best to keep the page open during a session.

Storage belongs to the browser and the site address in use. The local copy and the Cloudflare copy each have their own records. To move data between them, use the JSON export and restore controls. Restoring a backup replaces the current records. Download a copy first if you plan to keep both sets of records.

## Running the dashboard

### Online

Open the [deployed UniMate dashboard](https://unimate.juliana-lidya1.workers.dev/) in a browser. The sample records let you try the app immediately.

### Locally

1. Download and extract the HW9 UniMate source files.
2. Keep `index.html`, `style.css`, and `script.js` together in the same folder.
3. Open `index.html` in a browser.
4. Add a sample task or expense and refresh the page to check that the browser has saved it.

The dashboard runs from those three files. The optional grade tools below use Node.js.

## Development across assignments

| Assignment | Contribution |
| --- | --- |
| HW8 | Developed the student dashboard and organized the main views for tasks, focus sessions, expenses, and notes. |
| HW9 | Deployed the dashboard's three static files using Cloudflare Workers Static Assets and recorded the HTTPS demo URL. |
| HW10 | Created UniMate Grade Tools, a JavaScript package for weighted grades and target-score calculations. It runs as a standalone companion to the dashboard. |
| HW11 | Prepared this README to document the current project, the final checks, and the presentation plan. |

### HW10 companion package

UniMate Grade Tools exports two functions. `weightedAverage()` summarizes graded items using their relative weights. `requiredScore()` estimates the average needed on the remaining work to reach a target final grade.

Install the package in a Node.js project, save the example as `example.mjs`, and run `node example.mjs`.

```bash
npm install unimate-grade-tools-juli
```

```js
import { weightedAverage, requiredScore } from "unimate-grade-tools-juli";

const gradedItems = [
  { score: 80, weight: 30 },
  { score: 90, weight: 20 },
];

console.log(weightedAverage(gradedItems));    // 84
console.log(requiredScore(gradedItems, 85)); // 86
```

The two graded items make up 50% of the course and contribute 42 points toward the final grade. A target of 85 requires another 43 points from the remaining 50%, so the required average is 86. This package can be demonstrated separately from the web dashboard. [UniMate Grade Tools on npm](https://www.npmjs.com/package/unimate-grade-tools-juli)

## Final verification plan

| What to check | Expected result |
| --- | --- |
| Add, edit, and complete a task | The task and its deadline appear in the correct view. Marking it complete reduces the open-task count. |
| Search and task filters | Searching for part of a title finds the task. Open, Completed, and Overdue show the matching records. |
| Start, pause, and reset the timer | The countdown responds in both views. A completed session adds exactly 25 minutes. |
| Record and delete an expense | The amount appears in NT dollars and the Dashboard total updates after each change. |
| Reload after saving data | Tasks, expenses, and both note fields are still available in the same browser. |
| Export and restore a backup | A valid backup restores the sample records after confirmation. An invalid file leaves the current records in place. |
| Review desktop and mobile layouts | Navigation, forms, lists, and timer controls are usable at both screen sizes. |

Before submitting the final version, I plan to run these checks on the deployed dashboard, fix any issues I find, and add screenshots of the Dashboard, Tasks, and Focus pages with sample data.

## Presentation plan

1. **Introduce the problem.** Explain how I track assignments, study time, and daily expenses as a university student, and why I built UniMate.
2. **Demonstrate the dashboard.** Add an assignment, search for it in Tasks, and show where it appears on the Dashboard.
3. **Show a study session and an expense.** Start and pause the timer, then record an expense and point out the updated total.
4. **Explain data storage.** Save a note, reload the page, and download a backup to show how records can be kept or transferred.
5. **Close with what I learned.** Explain how the three source files work together and what I learned from deploying the site and packaging the grade calculations.

For the live timer demo, I will show the start and pause controls. A screenshot after a completed session can show how the study total updates without making the class wait through the full countdown.
