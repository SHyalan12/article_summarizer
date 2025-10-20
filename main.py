def show_best_results(results: dict):
    """Display the best (optimized v3) results."""
    print("\n" + "="*70)
    print("FINAL RESULTS (Optimized Prompts)")
    print("="*70)
    
    print("SUMMARY:")
    print(results["summary"]["v3_optimized"])
    
    print("KEY POINTS:")
    print(results["key_points"]["v3_optimized"])
    
    print("SENTIMENT ANALYSIS:")
    print(results["sentiment"]["v3_optimized"])


def main():
    """Main execution function."""
    
    # Sample article
    sample_article = """
    Problem Statement
    LLM evaluation is one of the most important challenges in current AI/ML research. Current evaluation methods are typically question–answer based: we ask an LLM a question, check its answer, and assess its correctness. This method is adapted by some widely used benchmarks including MMLU and Humanity’s Last Exam. The goal of this study is to quantitatively analyze popular LLM evaluation benchmarks to gain a comprehensive understanding of which subjects they cover, which are overrepresented, and which are underrepresented or entirely missing. For example, most existing evaluations focus heavily on math, coding, and reasoning, while paying much less attention to humanities and social science domains. This study aims to help the community identify which areas current benchmarks prioritize, and highlight underrepresented domains that could guide future evaluation efforts.
    Project Overview
    Collect benchmark questions
    We will start by gathering questions from well-known LLM evaluation benchmarks such as MMLU, Humanity’s Last Exam, and others. These benchmarks contain many multiple-choice or open-ended questions across different subjects.
    Learn about the Dewey Decimal Classification (DDC)
    The DDC system is a method used in libraries to organize knowledge into subjects. Unlike current benchmark classifications, which are often broad (for example, “math” or “social science”) and sometimes arbitrary, the DDC provides a more balanced and fine-grained representation of human knowledge. Because of this detailed structure, we can classify benchmark questions at a higher level of granularity and better understand which specific domains they cover.
    Map questions to DDC categories
    Each question from the benchmarks will be assigned to a DDC category that best fits its topic. For example, a question like “In Greek mythology, who was Jason's maternal great-grandfather?” would be placed under 292-Greek and Roman religion, while a question such as “Hummingbirds within Apodiformes uniquely have a bilaterally paired oval bone, a sesamoid embedded in the caudolateral portion of the expanded, cruciate aponeurosis of insertion of m. depressor caudae. How many paired tendons are supported by this sesamoid bone? Answer with a number.?” would fall under 598-Birds.
    Use LLMs to assist with classification
    Instead of classifying millions of benchmark questions by hand, we will design prompts and workflows that let an LLM suggest the most likely DDC category for each question. We will build an LLM-based classification system, then test and refine our prompts to make the classifications reliable and consistent.
    Analyze and Summarize the Findings
    After all questions are classified, we will count how many fall into each subject area to identify which topics are heavily represented (for example, math or coding) and which are underrepresented or missing. We will then use statistical and visualization tools to summarize and present these results. The results and methods will be written as a research paper and submitted to a top AI conference (such as ACL, ICML, COLM, or NeurIPS), depending on project completeness and upcoming submission deadlines.
    """
    
    try:
        # Initialize LLM client
        from llm_client import LLMClient
        from tasks.summarizer import summarize_article
        from tasks.key_points import extract_key_points
        from tasks.sentiment import analyze_sentiment
        
        client = LLMClient(verbose=True)
        
        print("\n" + "="*70)
        print("STARTING FULL ARTICLE ANALYSIS")
        print("="*70)
        print(f"Article length: {len(sample_article)} characters")
        
        # Run all three tasks
        results = {
            "summary": summarize_article(client, sample_article),
            "key_points": extract_key_points(client, sample_article),
            "sentiment": analyze_sentiment(client, sample_article)
        }
        
        # Show final results
        show_best_results(results)
        
        print("\n" + "="*70)
        print("Analysis complete!")
        print("="*70)
        
    except ValueError as e:
        print(f"Setup error: {e}")
        print("Please run: export OPENAI_API_KEY='your-key-here'")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()

