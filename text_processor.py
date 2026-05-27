"""
Advanced noise filtering and text processing module
Handles language-specific filler sounds and intelligent filtering
"""

import re
from typing import Dict, List, Optional, Tuple

class NoiseFilter:
    """Advanced noise filtering system"""
    
    # Language-specific filler sounds and patterns
    FILLER_SOUNDS = {
        'ru-RU': [
            (r'\bэ\b', 'russian_vowel_э'),
            (r'\bэм\b', 'russian_sound_эм'),
            (r'\bмм\b', 'russian_sound_мм'),
            (r'\bм\b', 'russian_sound_м'),
            (r'\bхм\b', 'russian_sound_хм'),
            (r'\bухе?\b', 'russian_sound_уха'),
            (r'\bеее\b', 'russian_sound_длинное_е'),
            (r'\bоооо\b', 'russian_sound_длинное_о'),
            (r'\bааа\b', 'russian_sound_длинное_а'),
        ],
        'en-US': [
            (r'\bum\b', 'english_filler_um'),
            (r'\buh\b', 'english_filler_uh'),
            (r'\buhh\b', 'english_filler_uhh'),
            (r'\bhmm\b', 'english_filler_hmm'),
            (r'\bah\b', 'english_filler_ah'),
            (r'\blike\b', 'english_filler_like'),
            (r'\byou\s+know\b', 'english_phrase_you_know'),
            (r'\byeah\b', 'english_filler_yeah'),
        ],
        'de-DE': [
            (r'\bäh\b', 'german_filler_äh'),
            (r'\bähm\b', 'german_filler_ähem'),
            (r'\bhm\b', 'german_filler_hm'),
            (r'\bmm\b', 'german_filler_mm'),
        ],
        'fr-FR': [
            (r'\beuh\b', 'french_filler_euh'),
            (r'\beuuh\b', 'french_filler_euuh'),
            (r'\bhmm\b', 'french_filler_hmm'),
            (r'\bahh\b', 'french_filler_ahh'),
        ],
        'uk-UA': [
            (r'\bе\b', 'ukrainian_filler_е'),
            (r'\bем\b', 'ukrainian_filler_ем'),
            (r'\bмм\b', 'ukrainian_filler_мм'),
            (r'\bм\b', 'ukrainian_filler_м'),
            (r'\bхм\b', 'ukrainian_filler_хм'),
            (r'\bааа\b', 'ukrainian_filler_ааа'),
        ],
    }
    
    # Common pause markers
    PAUSE_MARKERS = [
        r'\.{2,}',  # Multiple dots (pauses)
        r'\s{2,}',  # Multiple spaces
        r'…',       # Ellipsis character
    ]
    
    # Punctuation that shouldn't be doubled
    REDUNDANT_PUNCTUATION = [
        r'([.!?])\1{1,}',  # Double+ punctuation
        r',(\s*,)+',       # Multiple commas
    ]
    
    def __init__(self):
        self.stats = {
            'total_filtered': 0,
            'filler_sounds_removed': 0,
            'pauses_removed': 0,
            'spacing_fixed': 0,
        }
    
    def filter_text(self, text: str, language: str = 'ru-RU', aggressive: bool = False) -> str:
        """
        Main filtering function
        
        Args:
            text: Input text to filter
            language: Language code for filler detection
            aggressive: If True, apply more aggressive filtering
        
        Returns:
            Filtered text
        """
        if not text or not isinstance(text, str):
            return text
        
        filtered = text
        initial_length = len(filtered)
        
        # Step 1: Remove filler sounds
        filtered = self._remove_filler_sounds(filtered, language, aggressive)
        
        # Step 2: Remove pause markers
        filtered = self._remove_pauses(filtered)
        
        # Step 3: Fix spacing
        filtered = self._fix_spacing(filtered)
        
        # Step 4: Fix punctuation
        filtered = self._fix_punctuation(filtered)
        
        # Step 5: Trim
        filtered = filtered.strip()
        
        # Update stats
        self.stats['total_filtered'] += initial_length - len(filtered)
        
        return filtered
    
    def _remove_filler_sounds(self, text: str, language: str, aggressive: bool) -> str:
        """Remove language-specific filler sounds"""
        if language not in self.FILLER_SOUNDS:
            language = 'ru-RU'  # Default to Russian
        
        filtered = text
        fillers = self.FILLER_SOUNDS[language]
        
        for pattern, sound_type in fillers:
            # Standard removal
            new_filtered = re.sub(pattern, '', filtered, flags=re.IGNORECASE)
            
            # Count how many were removed
            if new_filtered != filtered:
                count = len(re.findall(pattern, filtered, flags=re.IGNORECASE))
                self.stats['filler_sounds_removed'] += count
            
            filtered = new_filtered
            
            # Aggressive mode: also remove as sub-words in longer words
            if aggressive and len(text) > 3:
                pattern_aggressive = pattern.replace(r'\b', '')
                filtered = re.sub(pattern_aggressive, '', filtered, flags=re.IGNORECASE)
        
        return filtered
    
    def _remove_pauses(self, text: str) -> str:
        """Remove pause markers"""
        filtered = text
        
        for pattern in self.PAUSE_MARKERS:
            new_filtered = re.sub(pattern, ' ', filtered)
            if new_filtered != filtered:
                self.stats['pauses_removed'] += len(re.findall(pattern, filtered))
            filtered = new_filtered
        
        return filtered
    
    def _fix_spacing(self, text: str) -> str:
        """Fix spacing issues"""
        filtered = text
        initial = filtered
        
        # Replace multiple spaces with single space
        filtered = re.sub(r'\s{2,}', ' ', filtered)
        
        # Ensure space after punctuation
        filtered = re.sub(r'([.!?])([A-Zа-яА-ЯЁё])', r'\1 \2', filtered)
        
        # Remove space before punctuation
        filtered = re.sub(r'\s+([.!?,;:])', r'\1', filtered)
        
        if filtered != initial:
            self.stats['spacing_fixed'] += 1
        
        return filtered
    
    def _fix_punctuation(self, text: str) -> str:
        """Fix redundant punctuation"""
        filtered = text
        
        for pattern in self.REDUNDANT_PUNCTUATION:
            # Keep only first instance
            filtered = re.sub(pattern, r'\1', filtered)
        
        return filtered
    
    def get_statistics(self) -> Dict[str, int]:
        """Get filtering statistics"""
        return self.stats.copy()
    
    def reset_statistics(self):
        """Reset statistics counter"""
        for key in self.stats:
            self.stats[key] = 0


class LanguageHelper:
    """Language and locale helper"""
    
    LANGUAGE_NAMES = {
        'ru-RU': 'Русский',
        'en-US': 'English (US)',
        'en-GB': 'English (UK)',
        'de-DE': 'Deutsch',
        'fr-FR': 'Français',
        'es-ES': 'Español',
        'uk-UA': 'Українська',
    }
    
    SENTENCE_ENDINGS = {
        'ru-RU': '!?.…',
        'en-US': '!?.…',
        'en-GB': '!?.…',
        'de-DE': '!?.…',
        'fr-FR': '!?.…',
        'es-ES': '!?.…¿¡',
        'uk-UA': '!?.…',
    }
    
    @staticmethod
    def get_language_name(language_code: str) -> str:
        """Get human-readable language name"""
        return LanguageHelper.LANGUAGE_NAMES.get(language_code, language_code)
    
    @staticmethod
    def capitalize_sentences(text: str, language: str = 'ru-RU') -> str:
        """
        Capitalize first letter of sentences
        Language-aware capitalization
        """
        if not text:
            return text
        
        result = []
        capitalize_next = True
        endings = LanguageHelper.SENTENCE_ENDINGS.get(language, '.!?')
        
        for i, char in enumerate(text):
            if capitalize_next and char.isalpha():
                result.append(char.upper())
                capitalize_next = False
            else:
                result.append(char)
                if char in endings and i + 1 < len(text):
                    # Look ahead for space or punctuation
                    next_char = text[i + 1]
                    if next_char.isspace() or next_char in endings:
                        capitalize_next = True
        
        return ''.join(result)
    
    @staticmethod
    def ensure_spacing_after_punctuation(text: str) -> str:
        """Ensure proper spacing after punctuation"""
        # Space after period, comma, exclamation, question
        text = re.sub(r'([.!?,;:])([A-Zа-яА-ЯЁё0-9])', r'\1 \2', text)
        return text
    
    @staticmethod
    def fix_quotes(text: str, language: str = 'ru-RU') -> str:
        """Fix quote marks to language-appropriate style"""
        if language.startswith('ru'):
            # Russian uses « and »
            text = re.sub(r'"', '«', text)
            text = re.sub(r'"', '»', text)
        return text


class SmartTextProcessor:
    """Combines filtering and processing for final output"""
    
    def __init__(self, language: str = 'ru-RU'):
        self.language = language
        self.filter = NoiseFilter()
        self.language_helper = LanguageHelper()
    
    def process(self, text: str, config: dict) -> str:
        """
        Process recognized text with all configured options
        
        Args:
            text: Raw recognized text
            config: Configuration dictionary with:
                - filter_noise: bool
                - auto_capitalize: bool
                - add_space_after_period: bool
                - fix_quotes: bool
        
        Returns:
            Processed text
        """
        if not text:
            return text
        
        result = text
        
        # Apply filtering
        if config.get('filter_noise', True):
            result = self.filter.filter_text(result, self.language)
        
        # Capitalize sentences
        if config.get('auto_capitalize', True):
            result = self.language_helper.capitalize_sentences(result, self.language)
        
        # Add space after period
        if config.get('add_space_after_period', True):
            result = self.language_helper.ensure_spacing_after_punctuation(result)
        
        # Fix quotes
        if config.get('fix_quotes', False):
            result = self.language_helper.fix_quotes(result, self.language)
        
        return result.strip()
