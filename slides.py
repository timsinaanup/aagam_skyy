from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

# Define colors (blue, black, white)
TITLE_COLOR = RGBColor(0x1F, 0x77, 0xB4)  # Blue
TEXT_COLOR = RGBColor(0x00, 0x00, 0x00)   # Black
BG_COLOR = RGBColor(0xFF, 0xFF, 0xFF)     # White

# Slides content per day
slides_content = {
    "Day 1: Introduction & Git Basics": [
        ("Welcome & Course Overview", ["Git + GitHub fundamentals and collaboration"]),
        ("What is Version Control?", ["Benefits and why Git is popular"]),
        ("Git vs GitHub", ["Local vs remote repositories explained"]),
        ("Installing Git and Setup", ["Configure username and email"]),
        ("Creating Your First Local Repo", ["git init"]),
        ("Git Workflow", ["Working directory, staging area, repository"]),
        ("Staging & Committing", ["git add", "git commit -m"]),
        ("Checking Status & Log", ["git status", "git log"]),
        ("Undoing Changes & Removing Files", ["git checkout -- <file>", "git rm"]),
        ("Using .gitignore", ["Ignore unnecessary files"]),
    ],
    "Day 2: Remote Repositories & Collaboration Basics": [
        ("What is a Remote Repo?", ["Introduction and use cases"]),
        ("Cloning Repos", ["git clone <url>"]),
        ("Adding/Removing Remotes", ["git remote add/remove"]),
        ("Pushing Code to GitHub", ["git push"]),
        ("Pulling & Fetching Updates", ["git pull", "git fetch"]),
        ("Branching Basics", ["git branch", "git checkout"]),
        ("Creating & Switching Branches", ["git checkout -b"]),
        ("Viewing Branches", ["git branch -a"]),
        ("Deleting Branches", ["git branch -d"]),
        ("Recap & Practice", ["Hands-on exercises"]),
    ],
    "Day 3: Branching & Merging": [
        ("Branching Concepts & Benefits", ["Why use branches"]),
        ("Merging Branches", ["git merge"]),
        ("Handling Merge Conflicts", ["Detect and resolve conflicts"]),
        ("Using git stash", ["Save work temporarily"]),
        ("Rebasing Basics", ["What is rebasing"]),
        ("Amending Commits", ["git commit --amend"]),
        ("Interactive Staging", ["Partial commits"]),
        ("Using Tags & Releases", ["Mark versions"]),
        ("Working with Forks & Upstream", ["Syncing forks"]),
        ("Recap & Practice", ["Hands-on exercises"]),
    ],
    "Day 4: Pull Requests & GitHub Collaboration": [
        ("Pull Requests Overview", ["What is a PR and why it matters"]),
        ("Creating PRs on GitHub", ["Step-by-step overview"]),
        ("Reviewing & Commenting on PRs", ["How to give feedback effectively"]),
        ("Merging & Closing PRs", ["Finalizing changes in the main branch"]),
        ("Using GitHub Issues & Project Boards", ["Tracking tasks and bugs"]),
        ("Protecting Branches & Required Reviews", ["Best practices for quality"]),
        ("GitHub Actions Basics", ["CI/CD introduction"]),
        ("Using .gitattributes", ["Handling line endings and merges"]),
        ("Managing Large Files with Git LFS", ["Handling big files"]),
        ("Recap & Practice", ["Hands-on exercises"]),
    ],
    "Day 5: Advanced Tips & Best Practices": [
        ("Writing Good Commit Messages", ["Meaningful and consistent"]),
        ("Branch Naming Conventions", ["Standard naming patterns"]),
        ("Using Git Hooks", ["Automate tasks on git events"]),
        ("Git Configuration & Aliases", ["Customize git commands"]),
        ("Security Best Practices", ["Avoid committing secrets"]),
        ("Resolving Conflicts Best Practices", ["Tips to handle merge conflicts"]),
        ("Automating Workflows with GitHub Actions", ["Advanced automation"]),
        ("Code Review Etiquette", ["Best practices for reviews"]),
        ("Maintaining a Clean Repo History", ["Rebase vs merge"]),
        ("Final Q&A & Resources", ["Next steps and learning materials"]),
    ],
}

def add_title_slide(prs, title):
    slide_layout = prs.slide_layouts[0]  # Title slide layout
    slide = prs.slides.add_slide(slide_layout)
    title_placeholder = slide.shapes.title
    subtitle_placeholder = slide.placeholders[1]

    # Set white background
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = BG_COLOR

    title_placeholder.text = title
    subtitle_placeholder.text = "5-Day Git & GitHub Bootcamp"

    # Title color
    title_placeholder.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    title_placeholder.text_frame.paragraphs[0].font.size = Pt(44)
    subtitle_placeholder.text_frame.paragraphs[0].font.color.rgb = TEXT_COLOR
    subtitle_placeholder.text_frame.paragraphs[0].font.size = Pt(24)

    return slide

def add_content_slide(prs, title, bullet_points):
    slide_layout = prs.slide_layouts[1]  # Title and Content
    slide = prs.slides.add_slide(slide_layout)
    shapes = slide.shapes

    # Set white background
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = BG_COLOR

    # Set title
    title_shape = shapes.title
    title_shape.text = title
    title_shape.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    title_shape.text_frame.paragraphs[0].font.size = Pt(32)

    # Add bullet points
    body_shape = shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.clear()  # Remove any default text

    for point in bullet_points:
        p = tf.add_paragraph()
        p.text = point
        p.level = 0
        p.font.size = Pt(20)
        p.font.color.rgb = TEXT_COLOR

    return slide

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.33)  # 16:9 ratio
    prs.slide_height = Inches(7.5)

    for day_title, slides in slides_content.items():
        add_title_slide(prs, day_title)
        for slide_title, bullets in slides:
            add_content_slide(prs, slide_title, bullets)

    prs.save("Git_GitHub_Bootcamp_7Day.pptx")
    print("Presentation created: Git_GitHub_Bootcamp_3Day.pptx")

if __name__ == "__main__":
    create_presentation()
