def summarize_article(llm_client, article_text: str, show_comparison: bool = True) -> dict:
    """
    Generate article summary with different prompt strategies.
    
    Args:
        llm_client: LLMClient instance
        article_text: The article to summarize
        show_comparison: Show v1 vs v2 vs v3 comparison
    
    Returns:
        Dictionary with summaries from different approaches
    """
    if llm_client.verbose:
        print("\n" + "="*70)
        print("TASK 1: ARTICLE SUMMARIZATION")
        print("="*70)
    
    results = {}
    
    # VERSION 1: Vague prompt - no structure or guidance
    if show_comparison:
        poor_prompt = f"""
        Summarize this article:
        
        {article_text}
        """
        
        summary_v1 = llm_client.query(poor_prompt, temperature=0.7)
        results["v1_poor"] = summary_v1
        
        if llm_client.verbose:
            print("VERSION 1: Vague prompt (no guidance)")
            print(f"   Output preview: {summary_v1[:200]}...")
    
    # VERSION 2: Better - specific length and content requirements
    better_prompt = f"""
    Write a concise summary of this article in 2-3 sentences.
    Focus on the main topic and key findings.
    
    Article:
    {article_text}
    
    Summary:
    """
    
    summary_v2 = llm_client.query(better_prompt, temperature=0.5)
    results["v2_better"] = summary_v2
    
    if llm_client.verbose:
        print("VERSION 2: Better prompt (specific constraints)")
        print(f"   Output preview: {summary_v2[:200]}...")
    
    # VERSION 3: Optimized - explicit format with sections
    optimized_prompt = f"""
    Analyze and summarize this article following these guidelines:
    
    1. Write a brief summary (2-3 sentences): Focus on WHAT happened
    2. Main point: State the single most important takeaway in ONE sentence
    
    Rules:
    - Be objective and factual
    - Use simple, clear language
    - Avoid opinions unless explicitly stated in the article
    
    Article:
    {article_text}
    
    Format your response as:
    SUMMARY: [2-3 sentences here]
    MAIN POINT: [one key sentence here]
    """
    
    summary_v3 = llm_client.query(optimized_prompt, temperature=0.3)
    results["v3_optimized"] = summary_v3
    
    if llm_client.verbose:
        print(" VERSION 3: Optimized (structured output)")
        print(f"   Output preview: {summary_v3[:200]}...")
    
    return results
