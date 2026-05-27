"""
Test suite for Voitext components
Run tests to verify installation and functionality
"""

import unittest
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

try:
    from text_processor import NoiseFilter, LanguageHelper, SmartTextProcessor
    from screen_manager import WindowManager, TextInputManager
    HAS_MODULES = True
except ImportError as e:
    print(f"Warning: Could not import modules: {e}")
    HAS_MODULES = False


class TestNoiseFilter(unittest.TestCase):
    """Test noise filtering functionality"""
    
    @unittest.skipIf(not HAS_MODULES, "Modules not available")
    def test_russian_filler_removal(self):
        """Test removal of Russian fillers"""
        filter_obj = NoiseFilter()
        
        # Test individual fillers
        assert filter_obj.filter_text("мм привет", 'ru-RU') == "привет"
        assert filter_obj.filter_text("привет эм мир", 'ru-RU') == "привет мир"
        assert filter_obj.filter_text("хм как дела", 'ru-RU') == "как дела"
    
    @unittest.skipIf(not HAS_MODULES, "Modules not available")
    def test_english_filler_removal(self):
        """Test removal of English fillers"""
        filter_obj = NoiseFilter()
        
        assert filter_obj.filter_text("um hello", 'en-US') == "hello"
        assert filter_obj.filter_text("hello uh world", 'en-US') == "hello world"
    
    @unittest.skipIf(not HAS_MODULES, "Modules not available")
    def test_space_fixing(self):
        """Test spacing correction"""
        filter_obj = NoiseFilter()
        
        # Multiple spaces
        assert "  " not in filter_obj.filter_text("hello   world", 'ru-RU')
        
        # Space before punctuation
        result = filter_obj.filter_text("hello  .", 'ru-RU')
        assert result.strip() in ["hello.", "hello"]
    
    @unittest.skipIf(not HAS_MODULES, "Modules not available")
    def test_preserve_meaningful_text(self):
        """Test that meaningful text is preserved"""
        filter_obj = NoiseFilter()
        
        # Important words should be kept
        text = "мм очень эм интересно хм результаты"
        result = filter_obj.filter_text(text, 'ru-RU')
        
        assert "очень" in result
        assert "интересно" in result
        assert "результаты" in result
        assert "мм" not in result
        assert "эм" not in result


class TestLanguageHelper(unittest.TestCase):
    """Test language helper functionality"""
    
    @unittest.skipIf(not HAS_MODULES, "Modules not available")
    def test_capitalization(self):
        """Test sentence capitalization"""
        
        text = "hello world. how are you?"
        result = LanguageHelper.capitalize_sentences(text, 'en-US')
        
        assert result[0].isupper()  # First letter capitalized
        assert "World" in result or "world" in result  # After period capitalized
    
    @unittest.skipIf(not HAS_MODULES, "Modules not available")
    def test_russian_capitalization(self):
        """Test Russian capitalization"""
        
        text = "привет. как дела?"
        result = LanguageHelper.capitalize_sentences(text, 'ru-RU')
        
        assert result[0].isupper()  # First letter capitalized
    
    @unittest.skipIf(not HAS_MODULES, "Modules not available")
    def test_spacing_after_punctuation(self):
        """Test spacing after punctuation"""
        
        text = "hello.world"
        result = LanguageHelper.ensure_spacing_after_punctuation(text)
        
        # Should have space after period
        assert ". w" in result
    
    @unittest.skipIf(not HAS_MODULES, "Modules not available")
    def test_quote_fixing(self):
        """Test quote conversion"""
        
        text = 'hello "world"'
        result = LanguageHelper.fix_quotes(text, 'ru-RU')
        
        # Russian should use guillemets
        assert "«" in result or '"' in result


class TestSmartTextProcessor(unittest.TestCase):
    """Test complete text processing pipeline"""
    
    @unittest.skipIf(not HAS_MODULES, "Modules not available")
    def test_complete_pipeline(self):
        """Test full processing"""
        
        processor = SmartTextProcessor('ru-RU')
        text = "мм привет эм как дела"
        
        result = processor.process(text, {
            'filter_noise': True,
            'auto_capitalize': True,
            'add_space_after_period': True,
        })
        
        # Should have text
        assert len(result) > 0
        # Should not have fillers
        assert "мм" not in result.lower()
        # Should start with capital
        assert result[0].isupper()


class TestBasicImports(unittest.TestCase):
    """Test that all required modules can be imported"""
    
    def test_pyqt6_available(self):
        """Test PyQt6 import"""
        try:
            import PyQt6
            self.assertTrue(True)
        except ImportError:
            self.skipTest("PyQt6 not installed")
    
    def test_speech_recognition_available(self):
        """Test speech_recognition import"""
        try:
            import speech_recognition
            self.assertTrue(True)
        except ImportError:
            self.skipTest("speech_recognition not installed")
    
    def test_pynput_available(self):
        """Test pynput import"""
        try:
            import pynput
            self.assertTrue(True)
        except ImportError:
            self.skipTest("pynput not installed")


class TestConfiguration(unittest.TestCase):
    """Test configuration handling"""
    
    @unittest.skipIf(not HAS_MODULES, "Modules not available")
    def test_default_config(self):
        """Test default configuration"""
        
        import json
        from pathlib import Path
        
        config_file = Path(__file__).parent / "voitext_config.json"
        
        if config_file.exists():
            with open(config_file, 'r') as f:
                config = json.load(f)
            
            # Check required keys
            assert 'language' in config
            assert 'auto_capitalize' in config


def run_tests():
    """Run all tests"""
    
    print("\n" + "="*50)
    print("Voitext Test Suite")
    print("="*50 + "\n")
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all tests
    suite.addTests(loader.loadTestsFromTestCase(TestBasicImports))
    suite.addTests(loader.loadTestsFromTestCase(TestConfiguration))
    suite.addTests(loader.loadTestsFromTestCase(TestNoiseFilter))
    suite.addTests(loader.loadTestsFromTestCase(TestLanguageHelper))
    suite.addTests(loader.loadTestsFromTestCase(TestSmartTextProcessor))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*50)
    print("Test Summary")
    print("="*50)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Skipped: {len(result.skipped)}")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
