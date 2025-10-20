def analyze_sentiment(llm_client, article_text: str, show_comparison: bool = True) -> dict:
    """
    Analyze article sentiment with different approaches.
    
    Args:
        llm_client: LLMClient instance
        article_text: The article to analyze
        show_comparison: Show different analysis methods
    
    Returns:
        Dictionary with sentiment analyses
    """
    if llm_client.verbose:
        print("\n" + "="*70)
        print("TASK 3: SENTIMENT ANALYSIS")
        print("="*70)
    
    results = {}
    
    # VERSION 1: Too simple - just asks for positive/negative
    if show_comparison:
        poor_prompt = f"""
        Is this article positive or negative?
        
        {article_text}
        """
        
        sentiment_v1 = llm_client.query(poor_prompt, temperature=0.7)
        results["v1_poor"] = sentiment_v1
        
        if llm_client.verbose:
            print("VERSION 1: Oversimplified")
            print(f"   Output preview: {sentiment_v1[:200]}...")
    
    # VERSION 2: Better - asks for reasoning
    better_prompt = f"""
    Analyze the sentiment of this article.
    Determine if it's positive, negative, or neutral.
    Explain your reasoning in 2-3 sentences.
    
    Article:
    {article_text}
    """
    
    sentiment_v2 = llm_client.query(better_prompt, temperature=0.5)
    results["v2_better"] = sentiment_v2
    
    if llm_client.verbose:
        print("VERSION 2: Better (with reasoning)")
        print(f"   Output preview: {sentiment_v2[:200]}...")
    
    # VERSION 3: Optimized - nuanced scoring with specific criteria
    optimized_prompt = f"""
    Analyze the sentiment and tone of this article.
    
    Provide:
    1. Overall sentiment: negative / neutral / positive
    2. Sentiment score: -100 (very negative) to +100 (very positive)
    3. Tone: (e.g., critical, celebratory, cautious, objective, etc.)
    4. Evidence: Quote 1-2 phrases from the article that support your analysis
    5. Subjectivity level: Is this news reporting (objective) or opinion piece (subjective)?
    
    Be specific and evidence-based. Don't just guess.
    
    Article:
    {article_text}
    
    SENTIMENT ANALYSIS:
    """
    
    sentiment_v3 = llm_client.query(optimized_prompt, temperature=0.3)
    results["v3_optimized"] = sentiment_v3
    
    if llm_client.verbose:
        print("VERSION 3: Optimized (nuanced with evidence)")
        print(f"   Includes: score, tone, evidence, subjectivity assessment")
        print(f"   Output preview: {sentiment_v3[:200]}...")
    
    return results
