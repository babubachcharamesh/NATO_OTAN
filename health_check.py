import sys
import os

# Add the current directory to sys.path so we can import from src
sys.path.append(os.getcwd())

def test_imports():
    print("Testing imports...")
    try:
        from src.utils import load_nato_data, load_spending_data, load_css
        import src.pages.overview
        import src.pages.map
        import src.pages.expansion
        import src.pages.timeline
        import src.pages.wars
        import src.pages.modern_conflicts
        import src.pages.military_power
        import src.pages.defense_spending
        import src.pages.search
        import src.pages.sources
        print("✅ All imports successful.")
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False
    return True

def test_data_loading():
    print("Testing data loading...")
    from src.utils import load_nato_data, load_spending_data
    try:
        nato_df = load_nato_data()
        print(f"✅ NATO data loaded: {len(nato_df)} rows.")
        if len(nato_df) != 32:
            print(f"⚠️ Warning: Expected 32 NATO members, found {len(nato_df)}.")
        
        spending_df = load_spending_data()
        print(f"✅ Spending data loaded: {len(spending_df)} rows.")
    except Exception as e:
        print(f"❌ Data loading failed: {e}")
        return False
    return True

if __name__ == "__main__":
    success = test_imports() and test_data_loading()
    if success:
        print("\n✨ Health check passed!")
        sys.exit(0)
    else:
        print("\n💥 Health check failed!")
        sys.exit(1)
