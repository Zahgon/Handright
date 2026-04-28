# coding: utf-8
import copy

from handright._util import *


class Feature(object):
    """**EXPERIMENT**
    The extra features.
    GRID_LAYOUT: use grid layout, default use flow layout.
    """
    GRID_LAYOUT = 1


class Template(object):
    """The parameter class for `handright.handwrite()`."""
    __slots__ = (
        "_background",
        "_font",
        "_line_spacing",
        "_fill",
        "_left_margin",
        "_top_margin",
        "_right_margin",
        "_bottom_margin",
        "_word_spacing",
        "_line_spacing_sigma",
        "_font_size_sigma",
        "_word_spacing_sigma",
        "_start_chars",
        "_end_chars",
        "_perturb_x_sigma",
        "_perturb_y_sigma",
        "_perturb_theta_sigma",
        "_features",
    )

    _DEFAULT_WORD_SPACING = 0

    _DEFAULT_LEFT_MARGIN = 0
    _DEFAULT_TOP_MARGIN = 0
    _DEFAULT_RIGHT_MARGIN = 0
    _DEFAULT_BOTTOM_MARGIN = 0

    _DEFAULT_START_CHARS = ""
    _DEFAULT_END_CHARS = "，。》？；：’”】｝、！％）,.>?;:]}!%)′″℃℉"

    _DEFAULT_PERTURB_THETA_SIGMA = 0.07

    _DEFAULT_FEATURES = frozenset()

    def __init__(
            self,
            background: PIL.Image.Image,
            font,
            line_spacing: Optional[int] = None,
            fill=None,
            left_margin: int = _DEFAULT_LEFT_MARGIN,
            top_margin: int = _DEFAULT_TOP_MARGIN,
            right_margin: int = _DEFAULT_RIGHT_MARGIN,
            bottom_margin: int = _DEFAULT_BOTTOM_MARGIN,
            word_spacing: int = _DEFAULT_WORD_SPACING,
            line_spacing_sigma: Optional[float] = None,
            font_size_sigma: Optional[float] = None,
            word_spacing_sigma: Optional[float] = None,
            start_chars: str = _DEFAULT_START_CHARS,
            end_chars: str = _DEFAULT_END_CHARS,
            perturb_x_sigma: Optional[float] = None,
            perturb_y_sigma: Optional[float] = None,
            perturb_theta_sigma: float = _DEFAULT_PERTURB_THETA_SIGMA,
            features: Set = _DEFAULT_FEATURES,
    ):
        """Note that, all the Integer parameters are in pixels.

        Although, it provides some reasonable default values for some
        parameters, it is strongly recommended to explicitly set these
        parameters according to the characteristic of a particular task.

        `font` should be a Pillow's font instance.

        `fill` is the pixel value filled to the background as font color, e.g.
        `(255, 0, 0)` for the backgrounds with RGB mode and `0` for the
        backgrounds with L mode.

        `word_spacing` can be less than `0`, but must be greater than
        `-font.size // 2`.

        `line_spacing_sigma`, `font_size_sigma` and `word_spacing_sigma` are the
        sigmas of the gauss distributions of line spacing, font size and word
        spacing, respectively.

        `start_chars` is the collection of Chars which should not be placed in
        the end of a line. `end_chars`, by contrast, is the collection of Chars
        which should not be placed in the beginning of a line.

        `perturb_x_sigma`, `perturb_y_sigma` and `perturb_theta_sigma` are the
        sigmas of the gauss distributions of the horizontal position, the
        vertical position and the rotation of strokes, respectively.

        **EXPERIMENT**
        Use `features` to turn on the extra features, see `handright.Feature`.
        """
        self.set_background(background)
        self.set_font(font)
        self.set_line_spacing(line_spacing)
        self.set_fill(fill)
        self.set_left_margin(left_margin)
        self.set_top_margin(top_margin)
        self.set_right_margin(right_margin)
        self.set_bottom_margin(bottom_margin)
        self.set_word_spacing(word_spacing)
        self.set_line_spacing_sigma(line_spacing_sigma)
        self.set_font_size_sigma(font_size_sigma)
        self.set_word_spacing_sigma(word_spacing_sigma)
        self.set_start_chars(start_chars)
        self.set_end_chars(end_chars)
        self.set_perturb_x_sigma(perturb_x_sigma)
        self.set_perturb_y_sigma(perturb_y_sigma)
        self.set_perturb_theta_sigma(perturb_theta_sigma)
        self.set_features(features)

    def __eq__(self, other) -> bool:
        return (isinstance(other, Template)
                and self._background == other._background
                and self._line_spacing == other._line_spacing
                and self._line_spacing_sigma == other._line_spacing_sigma
                and self._font_size_sigma == other._font_size_sigma
                and self._font == other._font
                and self._fill == other._fill
                and self._left_margin == other._left_margin
                and self._top_margin == other._top_margin
                and self._right_margin == other._right_margin
                and self._bottom_margin == other._bottom_margin
                and self._word_spacing == other._word_spacing
                and self._features == other._features
                and self._word_spacing_sigma == other._word_spacing_sigma
                and self._start_chars == other._start_chars
                and self._end_chars == other._end_chars
                and self._perturb_x_sigma == other._perturb_x_sigma
                and self._perturb_y_sigma == other._perturb_y_sigma
                and self._perturb_theta_sigma == other._perturb_theta_sigma)

    def set_background(self, background: PIL.Image.Image) -> None:
        pass

    def set_line_spacing(self, line_spacing: Optional[int] = None) -> None:
        pass

    def set_font(self, font) -> None:
        pass

    def set_fill(self, fill=None) -> None:
        pass

    def set_left_margin(self, left_margin: int = _DEFAULT_LEFT_MARGIN) -> None:
        pass

    def set_top_margin(self, top_margin: int = _DEFAULT_TOP_MARGIN) -> None:
        pass

    def set_right_margin(
            self, right_margin: int = _DEFAULT_RIGHT_MARGIN
    ) -> None:
        pass

    def set_bottom_margin(
            self, bottom_margin: int = _DEFAULT_BOTTOM_MARGIN
    ) -> None:
        pass

    def set_word_spacing(
            self, word_spacing: int = _DEFAULT_WORD_SPACING
    ) -> None:
        pass

    def set_features(self, features: Set = _DEFAULT_FEATURES) -> None:
        pass

    def set_line_spacing_sigma(
            self, line_spacing_sigma: Optional[float] = None
    ) -> None:
        pass

    def set_font_size_sigma(
            self, font_size_sigma: Optional[float] = None
    ) -> None:
        pass

    def set_word_spacing_sigma(
            self, word_spacing_sigma: Optional[float] = None
    ) -> None:
        pass

    def set_start_chars(self, start_chars: str = _DEFAULT_START_CHARS) -> None:
        pass

    def set_end_chars(self, end_chars: str = _DEFAULT_END_CHARS) -> None:
        pass

    def set_perturb_x_sigma(
            self, perturb_x_sigma: Optional[float] = None
    ) -> None:
        pass

    def set_perturb_y_sigma(
            self, perturb_y_sigma: Optional[float] = None
    ) -> None:
        pass

    def set_perturb_theta_sigma(
            self, perturb_theta_sigma: float = _DEFAULT_PERTURB_THETA_SIGMA
    ) -> None:
        pass

    def get_background(self) -> PIL.Image.Image:
        pass

    def get_line_spacing(self) -> int:
        pass

    def get_font(self):
        pass

    def get_fill(self):
        pass

    def get_left_margin(self) -> int:
        pass

    def get_top_margin(self) -> int:
        pass

    def get_right_margin(self) -> int:
        pass

    def get_bottom_margin(self) -> int:
        pass

    def get_word_spacing(self) -> int:
        pass

    def get_features(self) -> Set:
        pass

    def get_line_spacing_sigma(self) -> float:
        pass

    def get_font_size_sigma(self) -> float:
        pass

    def get_word_spacing_sigma(self) -> float:
        pass

    def get_start_chars(self) -> str:
        pass

    def get_end_chars(self) -> str:
        pass

    def get_perturb_x_sigma(self) -> float:
        pass

    def get_perturb_y_sigma(self) -> float:
        pass

    def get_perturb_theta_sigma(self) -> float:
        pass

    def get_size(self) -> Tuple[int, int]:
        pass

    def release_font_resource(self) -> None:
        """This method should be called before pickling corresponding instances.
        After that, the font property will become unavailable.
        """
        pass

    def __repr__(self) -> str:
        class_name = type(self).__name__
        return ("{class_name}("
                "background={self._background}, "
                "font={self._font}, "
                "line_spacing={self._line_spacing}, "
                "fill={self._fill}, "
                "left_margin={self._left_margin}, "
                "top_margin={self._top_margin}, "
                "right_margin={self._right_margin}, "
                "bottom_margin={self._bottom_margin}, "
                "word_spacing={self._word_spacing}, "
                "features={self._features}, "
                "line_spacing_sigma={self._line_spacing_sigma}, "
                "font_size_sigma={self._font_size_sigma}, "
                "word_spacing_sigma={self._word_spacing_sigma}, "
                "start_chars={self._start_chars}, "
                "end_chars={self._end_chars}, "
                "perturb_x_sigma={self._perturb_x_sigma}, "
                "perturb_y_sigma={self._perturb_y_sigma}, "
                "perturb_theta_sigma={self._perturb_theta_sigma})"
                ).format(class_name=class_name, self=self)


def copy_templates(templates: Iterable[Template]) -> Tuple[Template, ...]:
    pass
