import argparse
import os
from agents.product_owner import ProductOwnerAgent
from agents.architect import ArchitectAgent
from agents.senior_dev import SeniorDevAgent
from agents.developer import DeveloperAgent
from agents.qe import QEAgent
from agents.compilation_validator import CompilationValidator
from utils.file_manager import FileManager
from utils.project_namer import ProjectNamer
from utils.requirements_parser import RequirementsParser
from utils.knowledge_base import KnowledgeBase
from utils.config_validator import ConfigValidator

def main():
    parser = argparse.ArgumentParser(description="Gemini Agents System - Enhanced Multi-Agent Software Development")
    parser.add_argument("requirements_file", help="Path to requirements markdown file (e.g., requirements.md)")
    parser.add_argument("--max-iterations", type=int, default=4, help="Maximum bug fix iterations (default: 4)")
    args = parser.parse_args()

    print("="*70)
    print("GEMINI AGENTS SYSTEM - Enhanced Multi-Agent Workflow")
    print("="*70)
    print()
    
    # Load Knowledge Base
    print("📚 Loading Knowledge Base...")
    kb = KnowledgeBase()
    kb.load_all()
    tech_stack_name = "React + Node.js + MongoDB (Monolith)"
    tech_stack = kb.get_tech_stack(tech_stack_name)
    print(f"✓ Tech Stack: {tech_stack_name}")
    print()

    # Parse requirements file
    print("📄 Parsing requirements file...")
    try:
        requirements = RequirementsParser.parse_file(args.requirements_file)
        project_title = RequirementsParser.extract_project_name(requirements)
        print(f"✓ Requirements loaded: {project_title}\n")
    except Exception as e:
        print(f"❌ Error reading requirements file: {e}")
        return

    # Generate smart project name
    print("🏗️  Generating project name...")
    namer = ProjectNamer()
    project_name = namer.generate_project_name(project_title)
    
    # Create project folder with smart name
    counter = 1
    base_name = project_name
    while os.path.exists(project_name):
        project_name = f"{base_name}-{counter}"
        counter += 1
    
    os.makedirs(project_name)
    FileManager.create_project_structure(project_name)
    print(f"✓ Project folder created: {project_name}\n")

    # Phase 1: Product Owner - Create User Stories
    print("="*70)
    print("PHASE 1: PRODUCT OWNER - Creating User Stories")
    print("="*70)
    po = ProductOwnerAgent()
    user_stories = po.perform_task(project_title, context=requirements)
    FileManager.save_text_file(project_name, "docs/user_stories.md", user_stories)
    print(f"✓ User stories created\n")

    # Phase 2: Architect - Create HLD and LLD
    print("="*70)
    print("PHASE 2: ARCHITECT - Creating High-Level and Low-Level Designs")
    print("="*70)
    architect = ArchitectAgent()
    
    print("  Creating HLD...")
    hld = architect.create_hld(project_title, context=f"Requirements:\n{requirements}\n\nUser Stories:\n{user_stories}")
    FileManager.save_text_file(project_name, "docs/hld.md", hld)
    print("  ✓ HLD created")
    
    print("  Creating LLD...")
    lld = architect.create_lld(project_title, context=f"HLD:\n{hld}\n\nUser Stories:\n{user_stories}")
    FileManager.save_text_file(project_name, "docs/lld.md", lld)
    print("  ✓ LLD created\n")

    # Phase 3: Senior Dev - Create Technical Plan
    print("="*70)
    print("PHASE 3: SENIOR DEVELOPER - Creating Technical Implementation Plan")
    print("="*70)
    senior_dev = SeniorDevAgent(knowledge_base=kb)
    tech_plan = senior_dev.perform_task(project_title, context=f"HLD:\n{hld}\n\nLLD:\n{lld}")
    FileManager.save_text_file(project_name, "docs/technical_plan.md", tech_plan)
    print(f"✓ Technical plan created\n")

    # Phase 4 & 5: Development-QE Feedback Loop with Senior Dev Review
    print("="*70)
    print("PHASE 4-6: DEVELOPMENT, CODE REVIEW & QA FEEDBACK LOOP")
    print("="*70)
    
    developer = DeveloperAgent(knowledge_base=kb)
    qe = QEAgent()
    validator = ConfigValidator(tech_stack, kb)
    
    iteration = 1
    final_approved = False
    code_output = None
    combined_feedback = ""
    
    while iteration <= args.max_iterations and not final_approved:
        print(f"\n🔄 Iteration {iteration}/{args.max_iterations}")
        print("-" * 70)
        
        # Phase 4: Developer - Write/Fix Code
        print(f"  [Developer] Writing code...")
        context = f"Technical Plan:\n{tech_plan}\n\nLLD:\n{lld}"
        
        if combined_feedback:
            context += f"\n\n⚠️ FEEDBACK FROM PREVIOUS ITERATION:\n{combined_feedback}\n\nPlease fix the issues mentioned above."
        
        code_output = developer.perform_task(
            task=project_title,
            context=context,
            tech_stack_name=tech_stack_name,
            feedback=combined_feedback if combined_feedback else None
        )
        FileManager.save_text_file(project_name, f"docs/development_log_v{iteration}.md", code_output)
        
        print(f"  [Developer] Extracting and writing code files...")
        FileManager.parse_and_save_code(os.path.join(project_name, "src"), code_output)
        print(f"  ✓ Code generation complete (iteration {iteration})")
        
        # NEW: ConfigValidator - Auto-fix missing config files
        print(f"  [ConfigValidator] Validating configuration...")
        validation_result = validator.validate_project(os.path.join(project_name, "src"))
        
        if not validation_result['valid']:
            print(f"  ⚠️  Found {len(validation_result['issues'])} configuration issue(s)")
            print(f"      Critical: {validation_result['critical_count']}")
            
            # Auto-fix if possible
            if validation_result['auto_fixable']:
                print(f"  [ConfigValidator] Auto-fixing {len(validation_result['auto_fixable'])} issue(s)...")
                fixed = validator.auto_fix_issues(
                    os.path.join(project_name, "src"),
                    validation_result['auto_fixable']
                )
                if fixed:
                    print(f"  ✅ Auto-fixed: {', '.join(fixed)}")
        else:
            print(f"  ✅ All configuration files valid")
        
        # NEW: CompilationValidator - Run npm install and build
        print(f"  [CompilationValidator] Running compilation checks...")
        compilation_validator = CompilationValidator()
        compilation_result = compilation_validator.validate_project(project_name)
        
        print(f"  {compilation_result['summary']}")
        
        if not compilation_result['valid']:
            print(f"  ❌ Compilation failed with {len(compilation_result['errors'])} error(s)")
            for error in compilation_result['errors'][:3]:  # Show first 3
                print(f"      - {error['check']} ({error['location']})")
            
            # Add compilation errors to feedback
            comp_feedback = compilation_validator.format_feedback_for_developer(compilation_result)
            combined_feedback += f"\n\n{comp_feedback}"
            
            # Save compilation report
            FileManager.save_text_file(
                project_name,
                f"docs/compilation_report_v{iteration}.md",
                comp_feedback
            )
        else:
            print(f"  ✅ Compilation validation passed")

        
        # Phase 5: Senior Dev - Code Review
        print(f"  [Senior Dev] Performing code review...")
        review_result = senior_dev.review_code(project_title, tech_plan, code_output)
        FileManager.save_text_file(project_name, f"docs/senior_dev_review_v{iteration}.md", review_result["full_review"])
        
        senior_dev_approved = review_result["approved"]
        senior_dev_issues = review_result["critical_issues"]
        
        if senior_dev_approved:
            print(f"  ✅ Senior Dev APPROVED - Code follows technical plan")
        else:
            print(f"  ⚠️  Senior Dev REJECTED - {len(senior_dev_issues)} critical issue(s) found")
            for issue in senior_dev_issues[:3]:  # Show first 3 issues
                print(f"      - {issue}")
        
        # Phase 6: QE - Quality Analysis (only if Senior Dev approved or last iteration)
        qe_approved = False
        qe_issues = []
        
        if senior_dev_approved or iteration == args.max_iterations:
            print(f"  [QE] Performing quality analysis...")
            qe_report = qe.perform_task(
                project_title, 
                context=f"User Stories:\n{user_stories}\n\nDesign:\n{hld}\n\nCode:\n{code_output}"
            )
            FileManager.save_text_file(project_name, f"tests/qe_report_v{iteration}.md", qe_report)
            
            # Validate required files
            print(f"  [QE] Validating required files...")
            file_validation = qe.validate_required_files(project_name)
            
            if not file_validation["all_present"]:
                print(f"  ⚠️  Missing files detected:")
                for missing_file in file_validation["missing_files"]:
                    print(f"      - {missing_file}")
                    qe_issues.append(f"Missing file: {missing_file}")
            else:
                print(f"  ✓ All required files present")
                qe_approved = True
        else:
            print(f"  [QE] Skipped (waiting for Senior Dev approval)")
        
        # Decision: Approve or iterate
        if senior_dev_approved and qe_approved and iteration > 1:
            final_approved = True
            print(f"\n  ✅ FINAL APPROVAL - Both Senior Dev and QE approved!")
        elif iteration < args.max_iterations:
            print(f"\n  ⚠️  REJECTED - Sending feedback to Developer for fixes...")
            
            # Combine feedback from Senior Dev and QE
            combined_feedback = ""
            
            if not senior_dev_approved:
                combined_feedback += "SENIOR DEV CODE REVIEW FEEDBACK:\n"
                combined_feedback += review_result["feedback"] + "\n\n"
                combined_feedback += "Critical Issues:\n"
                for i, issue in enumerate(senior_dev_issues, 1):
                    combined_feedback += f"{i}. {issue}\n"
            
            if qe_issues:
                combined_feedback += "\nQE VALIDATION FEEDBACK:\n"
                for i, issue in enumerate(qe_issues, 1):
                    combined_feedback += f"{i}. {issue}\n"
            
            iteration += 1
        else:
            print(f"\n  ⚠️  Maximum iterations reached. Manual review required.")
            break
    
    # Generate final test artifacts
    print(f"\n  [QE] Generating test artifacts...")
    test_script = qe.generate_test_script(project_name)
    FileManager.save_text_file(project_name, "tests/run_tests.sh", test_script)
    
    from utils.ui_tester import UITester
    ui_test_plan = UITester.generate_ui_test_plan(project_name)
    FileManager.save_text_file(project_name, "tests/ui_test_plan.md", ui_test_plan)
    
    test_instructions = UITester.create_test_instructions(project_name)
    FileManager.save_text_file(project_name, "tests/TESTING_GUIDE.md", test_instructions)
    
    os.makedirs(os.path.join(project_name, "tests", "screenshots"), exist_ok=True)
    
    print(f"✓ Development-QA loop complete ({iteration} iteration(s))\n")

    # Summary
    status_icon = '✅ Approved' if final_approved else '⚠️  Needs Review'
    
    summary = f"""
{'='*70}
✅ PROJECT GENERATION COMPLETE!
{'='*70}

📁 Project Location: {project_name}

📊 Process Summary:
   - Iterations: {iteration}
   - Final Status: {status_icon}

📋 Deliverables:
   ├── docs/
   │   ├── user_stories.md
   │   ├── hld.md
   │   ├── lld.md
   │   ├── technical_plan.md
   │   ├── development_log_v*.md (code iterations)
   │   └── senior_dev_review_v*.md (code reviews)
   ├── src/
   │   └── [generated code files]
   └── tests/
       ├── qe_report_v*.md (QE reports per iteration)
       ├── ui_test_plan.md
       ├── TESTING_GUIDE.md
       ├── run_tests.sh
       └── screenshots/

🚀 Next Steps:
   1. Review Senior Dev code review: docs/senior_dev_review_v{iteration}.md
   2. Review the latest QE report: tests/qe_report_v{iteration}.md
   3. Follow the testing guide: tests/TESTING_GUIDE.md
   4. Run automated checks: bash tests/run_tests.sh
   5. Check the generated code in src/
   6. Follow setup instructions in src/README.md
"""
    
    print(summary)

if __name__ == "__main__":
    main()
