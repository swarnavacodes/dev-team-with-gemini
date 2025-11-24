import os
import time
import subprocess

class UITester:
    """
    Helper class for QE agent to perform UI testing
    Captures screenshots and validates UI functionality
    """
    
    @staticmethod
    def wait_for_server(url: str, timeout: int = 30) -> bool:
        """Wait for server to be ready"""
        import requests
        start_time = time.time()
        while time.time() - start_time < timeout:
            try:
                response = requests.get(url, timeout=2)
                if response.status_code < 500:
                    return True
            except:
                time.sleep(1)
        return False
    
    @staticmethod
    def generate_ui_test_plan(project_path: str) -> str:
        """
        Generate a UI test plan document
        """
        test_plan = """# UI Testing Plan

## Manual Testing Checklist

### 1. Visual Testing
- [ ] Page loads without errors
- [ ] All UI components render correctly
- [ ] Colors and styling are consistent
- [ ] Responsive design works on different screen sizes
- [ ] No layout breaks or overlapping elements

### 2. Functional Testing
- [ ] Add new todo item
- [ ] Edit existing todo item
- [ ] Mark todo as complete/incomplete
- [ ] Delete todo item
- [ ] Search functionality works
- [ ] Filter by status works
- [ ] Filter by priority works
- [ ] Sort functionality works

### 3. Input Validation
- [ ] Empty title shows error
- [ ] Long title (>200 chars) is handled
- [ ] Special characters in title/description work
- [ ] Date picker works correctly
- [ ] Priority selection works

### 4. Error Handling
- [ ] Network error shows user-friendly message
- [ ] Server error shows appropriate message
- [ ] Loading states display correctly
- [ ] Success notifications appear

### 5. Accessibility
- [ ] Tab navigation works through all elements
- [ ] Enter key submits forms
- [ ] Escape key cancels actions
- [ ] Focus indicators are visible
- [ ] Color contrast is sufficient

### 6. Performance
- [ ] Page loads in < 2 seconds
- [ ] No lag when adding/editing items
- [ ] Smooth animations
- [ ] No console errors

## Automated UI Testing (Future)

To add automated UI tests, consider:
- Cypress for E2E testing
- React Testing Library for component tests
- Jest for unit tests

## Screenshot Locations

Screenshots will be saved to: `tests/screenshots/`

Recommended screenshots:
1. `initial-load.png` - Empty state
2. `with-todos.png` - List with multiple items
3. `add-todo.png` - Add todo form
4. `edit-todo.png` - Edit mode
5. `filters.png` - Filtering in action
6. `mobile-view.png` - Mobile responsive view
"""
        return test_plan
    
    @staticmethod
    def create_test_instructions(project_path: str) -> str:
        """
        Create step-by-step testing instructions
        """
        instructions = """# Testing Instructions

## Prerequisites
- Docker Desktop running
- Node.js installed
- Two terminal windows

## Step 1: Start MongoDB
```bash
cd {project_path}
docker-compose up -d
```

## Step 2: Start Backend Server
```bash
cd src/server
npm install
npm start
```

Wait for: "Server is running on port 5000" and "Connected to MongoDB"

## Step 3: Start Frontend Client (New Terminal)
```bash
cd src/client
npm install
npm start
```

Wait for: "webpack compiled successfully"
Browser should auto-open to http://localhost:3000

## Step 4: Manual Testing

### Test Case 1: Add Todo
1. Type "Buy groceries" in the input field
2. Select priority: High
3. Add tag: "shopping"
4. Click "Add" button
5. **Expected**: Todo appears in the list with red badge

### Test Case 2: Mark Complete
1. Click the checkbox next to "Buy groceries"
2. **Expected**: Item gets strikethrough styling

### Test Case 3: Filter
1. Click "Active" filter
2. **Expected**: Completed items are hidden

### Test Case 4: Search
1. Type "groceries" in search box
2. **Expected**: Only matching items show

### Test Case 5: Delete
1. Click delete button on a todo
2. **Expected**: Item is removed from list

## Step 5: API Testing (Optional)

Visit: http://localhost:5000/api-docs

Test each endpoint in Swagger UI:
- GET /api/todos
- POST /api/todos
- PUT /api/todos/:id
- DELETE /api/todos/:id

## Step 6: Cleanup
```bash
# Stop servers (Ctrl+C in both terminals)
# Stop MongoDB
docker-compose down
```

## Reporting Issues

If you find bugs, document:
- Steps to reproduce
- Expected behavior
- Actual behavior
- Screenshots if applicable
- Browser console errors
"""
        return instructions.format(project_path=project_path)
