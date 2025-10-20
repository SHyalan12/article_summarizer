def extract_key_points(llm_client, article_text: str, show_comparison: bool = True) -> dict:
    """
    Extract key points with different strategies.
    
    Args:
        llm_client: LLMClient instance
        article_text: The article to analyze
        show_comparison: Show different extraction methods
    
    Returns:
        Dictionary with key points from different approaches
    """
    if llm_client.verbose:
        print("\n" + "="*70)
        print("TASK 2: KEY POINTS EXTRACTION")
        print("="*70)
    
    results = {}
    
    # VERSION 1: Too vague - asks for "points" without structure
    if show_comparison:
        poor_prompt = f"""
        What are the key points in this article?
        
        {article_text}
        """
        
        points_v1 = llm_client.query(poor_prompt, temperature=0.7)
        results["v1_poor"] = points_v1
        
        if llm_client.verbose:
            print("VERSION 1: Unstructured request")
            print(f"   Output preview: {points_v1[:200]}...")
    
    # VERSION 2: Better - specifies number and format
    better_prompt = f"""
    Extract the 5 most important points from this article.
    List them as bullet points.
    
    Article:
    {article_text}
    
    Key Points:
    """
    
    points_v2 = llm_client.query(better_prompt, temperature=0.4)
    results["v2_better"] = points_v2
    
    if llm_client.verbose:
        print("VERSION 2: Better (numbered, specific count)")
        print(f"   Output preview: {points_v2[:200]}...")
    
    # VERSION 3: Optimized - explicit criteria for "key"
    optimized_prompt = f"""
    Extract the 5 MOST IMPORTANT points from this article.
    
    "Most important" means: factual claims that significantly impact 
    understanding the article's main message.
    
    Format as a numbered list with 1 sentence per point.
    Each point should be:
    - Specific and factual (not vague)
    - Self-contained (understandable without the full article)
    - Important to the main narrative
    
    Article:
    {article_text}
    
    KEY POINTS:
    """
    
    points_v3 = llm_client.query(optimized_prompt, temperature=0.3)
    results["v3_optimized"] = points_v3
    
    if llm_client.verbose:
        print("VERSION 3: Optimized (explicit criteria)")
        print(f"   Output preview: {points_v3[:200]}...")
    
    return results