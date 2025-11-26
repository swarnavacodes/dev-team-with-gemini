# Testing Guide: Knowledge Base Foundation

## Quick Test Commands

### Test 1: Monolith Mode (Original Workflow)
```bash
python main.py examples/todo_app_requirements.md
```

**Expected Result:**
- ✅ Knowledge base loads (2 tech stacks)
- ✅ Generates single monolith app
- ✅ Creates: docs/, src/, tests/
- ✅ Senior Dev code review runs
- ✅ QE validation runs
- ⏱️ Time: ~5-10 minutes

**What to Check:**
1. Project folder created (e.g., `todo-app-phase1/`)
2. `src/client/tailwind.config.js` exists
3. `src/server/.env` exists
4. `docs/senior_dev_review_v*.md` shows approval/rejection
5. `tests/qe_report_v*.md` shows validation results

---

### Test 2: Startup Microservices Mode (NEW!)
```bash
python main.py examples/todo_app_requirements.md --mode startup-microservices
```

**Expected Result:**
- ✅ Knowledge base loads
- ✅ Market Researcher analyzes business idea
- ✅ Business Architect identifies 3 services
- ✅ Business Analyst creates requirements per service
- ✅ Product Owner creates user stories per service
- ✅ Architect creates HLD per service
- ⏱️ Time: ~10-15 minutes (3 services × multiple agents)

**What to Check:**
1. `business/market_research.md` - Market analysis
2. `business/business_architecture.md` - Service decomposition
3. `requirements/customer_service_requirements.md` - Detailed requirements
4. `product/customer_service_user_stories.md` - User stories
5. `services/customer_service/docs/hld.md` - Technical design

**Expected Services:**
- `customer_service`
- `kitchen_service`
- `delivery_service`

---

### Test 3: Custom Tech Stack
```bash
python main.py examples/todo_app_requirements.md --tech-stack "React + Node.js + MongoDB (Monolith)"
```

**Expected Result:**
- ✅ Uses specified tech stack
- ✅ Same as Test 1

---

## Detailed Expectations

### Monolith Mode Output Structure
```
todo-app-phase1/
├── docs/
│   ├── user_stories.md          ✅ Product Owner output
│   ├── hld.md                   ✅ Architect HLD
│   ├── lld.md                   ✅ Architect LLD
│   ├── technical_plan.md        ✅ Senior Dev plan
│   ├── development_log_v1.md    ✅ Developer iteration 1
│   ├── development_log_v2.md    ✅ Developer iteration 2 (if needed)
│   ├── senior_dev_review_v1.md  ✅ NEW! Code review
│   └── senior_dev_review_v2.md  ✅ NEW! Second review
├── src/
│   ├── client/
│   │   ├── package.json
│   │   ├── tailwind.config.js   ✅ Should exist!
│   │   ├── postcss.config.js    ✅ Should exist!
│   │   ├── public/
│   │   │   └── index.html       ✅ Should exist!
│   │   └── src/
│   │       ├── App.js
│   │       ├── index.css        ✅ Should have @tailwind directives
│   │       └── components/
│   └── server/
│       ├── package.json
│       ├── .env                 ✅ Should exist!
│       ├── app.js
│       ├── models/
│       ├── routes/
│       └── controllers/
├── tests/
│   ├── qe_report_v1.md          ✅ QE iteration 1
│   ├── qe_report_v2.md          ✅ QE iteration 2
│   ├── ui_test_plan.md
│   ├── TESTING_GUIDE.md
│   └── run_tests.sh
└── docker-compose.yml           ✅ Should exist!
```

### Startup Microservices Output Structure
```
todo-app-phase1/
├── business/
│   ├── market_research.md       ✅ NEW! Market analysis
│   └── business_architecture.md ✅ NEW! Process flows
├── requirements/
│   ├── customer_service_requirements.md  ✅ NEW!
│   ├── kitchen_service_requirements.md   ✅ NEW!
│   └── delivery_service_requirements.md  ✅ NEW!
├── product/
│   ├── customer_service_user_stories.md  ✅ NEW!
│   ├── kitchen_service_user_stories.md   ✅ NEW!
│   └── delivery_service_user_stories.md  ✅ NEW!
├── services/
│   ├── customer_service/
│   │   └── docs/
│   │       └── hld.md           ✅ NEW! Per-service design
│   ├── kitchen_service/
│   │   └── docs/hld.md
│   └── delivery_service/
│       └── docs/hld.md
└── docs/                        (from original structure)
```

---

## What Each Agent Should Produce

### Market Researcher Agent
**File:** `business/market_research.md`

**Should Include:**
- Market size and trends
- Top 3-5 competitors analysis
- Customer personas (primary, secondary)
- Revenue potential estimate
- Key risks and success factors
- Recommendations (proceed/don't proceed)

**Quality Check:**
- ✅ Specific competitor names (DoorDash, Uber Eats, etc.)
- ✅ Realistic market size estimates
- ✅ Clear customer personas with pain points
- ✅ Actionable recommendations

---

### Business Architect Agent
**File:** `business/business_architecture.md`

**Should Include:**
- Business capability map (customer-facing, operational, support)
- Process flows (order-to-delivery, kitchen operations)
- Stakeholder map
- Business rules
- **Service decomposition** (3-5 services identified)

**Quality Check:**
- ✅ Clear service boundaries
- ✅ Process flows with decision points
- ✅ Business rules are specific
- ✅ Services align with capabilities

---

### Business Analyst Agent (per service)
**Files:** `requirements/[service]_requirements.md`

**Should Include:**
- Functional requirements
- Use case scenarios (happy path, alternatives, exceptions)
- Business rules
- Data requirements
- Success metrics (KPIs)
- Acceptance criteria

**Quality Check:**
- ✅ Requirements are specific and testable
- ✅ Use cases cover edge cases
- ✅ KPIs are measurable
- ✅ Acceptance criteria are clear

---

### Senior Dev Code Review (Monolith Mode)
**Files:** `docs/senior_dev_review_v*.md`

**Should Include:**
- Review status (APPROVED/REJECTED)
- Critical issues list
- Medium/minor issues
- Feedback for developer
- Approval decision rationale

**Quality Check:**
- ✅ Catches missing Tailwind config
- ✅ Identifies missing .env files
- ✅ Validates configuration completeness
- ✅ Provides actionable feedback

---

## Common Issues & Troubleshooting

### Issue 1: "Tech stack not found"
**Error:** `❌ Tech stack 'X' not found in knowledge base`

**Solution:**
```bash
# Check available stacks
python -c "from utils.knowledge_base import KnowledgeBase; kb = KnowledgeBase(); kb.load_all(); print(kb.list_tech_stacks())"
```

**Expected Output:**
```
['React + Node.js + MongoDB (Monolith)', 'Microservices with Docker (Local Development)']
```

---

### Issue 2: Empty business analysis
**Symptom:** `business/market_research.md` is very short or generic

**Likely Cause:** LLM needs more context

**Solution:** Add more detail to requirements file

---

### Issue 3: Services not identified
**Symptom:** Startup microservices mode shows 0 services

**Likely Cause:** Tech stack YAML missing `example_services`

**Check:** `knowledge_base/tech_stacks/microservices_docker_local.yaml` has `example_services` section

---

### Issue 4: Senior Dev always approves
**Symptom:** Code review never rejects, even with missing files

**Likely Cause:** Review logic needs refinement

**Check:** `docs/senior_dev_review_v1.md` for actual issues found

---

## Performance Expectations

### Monolith Mode (2 iterations):
- **Phase 1** (PO): ~30-60 seconds
- **Phase 2** (Architect HLD): ~30-60 seconds
- **Phase 3** (Architect LLD): ~30-60 seconds
- **Phase 4** (Senior Dev Plan): ~30-60 seconds
- **Phase 5-6** (Dev Loop):
  - Iteration 1: ~2-3 minutes (Dev + Senior Dev Review + QE)
  - Iteration 2: ~2-3 minutes (if rejected)
- **Total:** ~5-10 minutes

### Startup Microservices Mode (3 services):
- **Phase 1** (Market Research): ~1-2 minutes
- **Phase 2** (Business Architecture): ~1-2 minutes
- **Phase 3-4** (Per Service):
  - Service 1: ~2-3 minutes (BA + PO + Architect)
  - Service 2: ~2-3 minutes
  - Service 3: ~2-3 minutes
- **Total:** ~10-15 minutes

---

## Success Criteria

### Monolith Mode Success:
- ✅ All configuration files present
- ✅ Senior Dev review catches issues
- ✅ QE validation passes (or provides feedback)
- ✅ Code is structured properly
- ✅ At least 1 iteration completes

### Startup Microservices Success:
- ✅ Business analysis is comprehensive
- ✅ 3 services identified
- ✅ Each service has requirements, user stories, HLD
- ✅ Service boundaries make sense
- ✅ No duplicate responsibilities across services

---

## Next Steps After Testing

### If Monolith Mode Works:
1. Try with different requirements files
2. Test with `--max-iterations 3`
3. Verify generated code actually runs

### If Startup Microservices Works:
1. Implement full code generation per service
2. Add docker-compose.yml generation
3. Add service-to-service communication code

### If Issues Found:
1. Check agent prompts
2. Review knowledge base YAML files
3. Add more validation rules
4. Enhance feedback loops

---

## Quick Validation Script

```bash
# Test monolith mode
python main.py examples/todo_app_requirements.md

# Check if key files exist
ls todo-app-phase1/src/client/tailwind.config.js
ls todo-app-phase1/src/server/.env
ls todo-app-phase1/docs/senior_dev_review_v1.md

# Test microservices mode
python main.py examples/todo_app_requirements.md --mode startup-microservices

# Check if business analysis exists
ls todo-app-phase1/business/market_research.md
ls todo-app-phase1/requirements/customer_service_requirements.md
```

---

**Ready to test? Start with Test 1 (Monolith Mode) to verify the foundation works!** 🚀
