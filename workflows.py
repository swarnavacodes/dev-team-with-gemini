
def run_startup_microservices_workflow(project_name, project_title, requirements, tech_stack, kb, args):
    """
    Startup microservices workflow with business layer agents
    """
    print("="*70)
    print("STARTUP MICROSERVICES WORKFLOW")
    print("="*70)
    print()
    
    # Phase 1: Market Research
    print("="*70)
    print("PHASE 1: MARKET RESEARCH")
    print("="*70)
    market_researcher = MarketResearcherAgent()
    market_research = market_researcher.perform_task(requirements)
    FileManager.save_text_file(project_name, "business/market_research.md", market_research)
    print("✓ Market research complete\n")
    
    # Phase 2: Business Architecture
    print("="*70)
    print("PHASE 2: BUSINESS ARCHITECTURE")
    print("="*70)
    business_architect = BusinessArchitectAgent()
    business_arch = business_architect.perform_task(market_research)
    FileManager.save_text_file(project_name, "business/business_architecture.md", business_arch)
    print("✓ Business architecture complete\n")
    
    # Phase 3: Service Decomposition (from business architecture)
    # TODO: Parse business_arch to identify services
    # For now, use example services from tech stack
    services = tech_stack.get('example_services', {})
    
    print(f"✓ Identified {len(services)} services: {list(services.keys())}\n")
    
    # Phase 4: Per-Service Requirements & Development
    for service_name, service_config in services.items():
        print("="*70)
        print(f"SERVICE: {service_name.upper()}")
        print("="*70)
        
        # Business Analyst for this service
        print(f"  [Business Analyst] Creating requirements for {service_name}...")
        ba = BusinessAnalystAgent(service_name)
        service_requirements = ba.perform_task(business_arch)
        FileManager.save_text_file(project_name, f"requirements/{service_name}_requirements.md", service_requirements)
        
        # Product Owner for this service
        print(f"  [Product Owner] Creating user stories for {service_name}...")
        po = ProductOwnerAgent()
        user_stories = po.perform_task(project_title, context=service_requirements)
        FileManager.save_text_file(project_name, f"product/{service_name}_user_stories.md", user_stories)
        
        # Technical workflow (simplified for now - can add full dev loop later)
        print(f"  [Architect] Creating design for {service_name}...")
        architect = ArchitectAgent()
        hld = architect.create_hld(project_title, context=user_stories)
        FileManager.save_text_file(project_name, f"services/{service_name}/docs/hld.md", hld)
        
        print(f"✓ {service_name} requirements and design complete\n")
    
    # Phase 5: Infrastructure
    print("="*70)
    print("PHASE 5: INFRASTRUCTURE")
    print("="*70)
    print("  [TODO] Generate docker-compose.yml")
    print("  [TODO] Generate nginx.conf")
    print("  [TODO] Generate service Dockerfiles")
    print()
    
    print("="*70)
    print("✅ STARTUP MICROSERVICES PROJECT COMPLETE!")
    print("="*70)
    print(f"\n📁 Project Location: {project_name}")
    print(f"\n📊 Generated:")
    print(f"   - Business analysis (market research, architecture)")
    print(f"   - {len(services)} service requirements")
    print(f"   - {len(services)} service designs")
    print(f"\n🚧 Next Steps:")
    print(f"   1. Review business/market_research.md")
    print(f"   2. Review business/business_architecture.md")
    print(f"   3. Review service requirements in requirements/")
    print(f"   4. Implement full code generation per service")
    print()

def run_enterprise_workflow(project_name, project_title, requirements, tech_stack, kb, args):
    """
    Enterprise workflow (placeholder for future implementation)
    """
    print("="*70)
    print("ENTERPRISE WORKFLOW - Coming Soon!")
    print("="*70)
    print()
    print("Enterprise workflow will include:")
    print("  - Full business discovery phase")
    print("  - Multiple business analysts per domain")
    print("  - Principal architect review")
    print("  - Comprehensive microservices (10+ services)")
    print("  - Full DevOps automation")
    print("  - Security and compliance checks")
    print()
    print("For now, use --mode startup-microservices")
    print()

