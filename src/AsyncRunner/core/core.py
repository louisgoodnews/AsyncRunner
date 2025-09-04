"""
Author: Louis Goodnews
Date: 2025-08-31

AsyncRunner is a class that provides synchronous access to asynchronous coroutines.
It manages a global or temporary event loop and handles nested loops
safely, returning results synchronously. Temporary loop behavior
and caching can be configured by the user.
"""

import asyncio
import inspect

from concurrent.futures import Future
from typing import Any, Coroutine, Final, List, Optional

from Logger import Logger


__all__: Final[List[str]] = ["AsyncRunner"]


class NotACoroutineError(TypeError):
    """
    An exception that is raised when the provided function is not a coroutine.
    """

    pass


class AsyncRunner:
    """
    AsyncRunner provides synchronous access to asynchronous coroutines.
    It manages a global or temporary event loop and handles nested loops
    safely, returning results synchronously. Temporary loop behavior
    and caching can be configured by the user.
    """

    # The global loop
    _GLOBAL_LOOP: Optional[asyncio.AbstractEventLoop] = None

    # Initialize this class' Logger instance
    _LOGGER: Final[Logger] = Logger.get_logger(name=__name__)

    # The temporary loop cache
    _TEMP_LOOP_CACHE: Optional[asyncio.AbstractEventLoop] = None

    # Whether to persist the temporary loop
    _TEMP_LOOP_PERSISTENT: bool = False

    @classmethod
    def set_temp_loop_mode(
        cls,
        persistent: bool,
    ) -> None:
        """
        Configure temporary loop behavior.

        :param persistent: Whether to persist the temporary loop.
        :type persistent: bool

        :return: None
        :rtype: None
        """
        cls._TEMP_LOOP_PERSISTENT = persistent

    @classmethod
    def is_coroutine(
        cls,
        obj: Any,
    ) -> bool:
        """
        Check if an object is a coroutine or coroutine function.

        :param obj: The object to check.
        :type obj: Any

        :return: True if the object is a coroutine or coroutine function, False otherwise.
        :rtype: bool
        """
        return inspect.iscoroutine(obj) or inspect.iscoroutinefunction(obj)

    @classmethod
    def _get_or_create_loop(
        cls,
        global_loop: bool = True,
    ) -> asyncio.AbstractEventLoop:
        """
        Get or create an event loop.

        :param global_loop: Whether to use the global loop or create a temporary loop.
        :type global_loop: bool

        :return: The event loop.
        :rtype: asyncio.AbstractEventLoop
        """

        # Check if global loop is available
        if global_loop:
            # Check if global loop is available and create a new one if not
            if cls._GLOBAL_LOOP is None or cls._GLOBAL_LOOP.is_closed():

                # Create a new global loop
                cls._GLOBAL_LOOP = asyncio.new_event_loop()

                # Set the global loop
                asyncio.set_event_loop(cls._GLOBAL_LOOP)

            # Return the global loop
            return cls._GLOBAL_LOOP

        # If no global loop is available, create a temporary loop
        else:
            # Check if temporary loop is available and create a new one if not
            if cls._TEMP_LOOP_CACHE is None or cls._TEMP_LOOP_CACHE.is_closed():

                # Create a new temporary loop
                cls._TEMP_LOOP_CACHE = asyncio.new_event_loop()

            # Return the temporary loop
            return cls._TEMP_LOOP_CACHE

    @classmethod
    def _prepare_coroutine(
        cls,
        coro_or_func: Any,
    ) -> Coroutine:
        """
        Converts a coroutine function or coroutine object into a coroutine object.
        Raises NotACoroutineError if it's not a coroutine and cannot be wrapped.

        :param coro_or_func: The coroutine function or coroutine object to convert.
        :type coro_or_func: Any

        :return: The coroutine object.
        :rtype: Coroutine
        """

        # Check if the object is a coroutine
        if inspect.iscoroutine(coro_or_func):
            # Return the coroutine object
            return coro_or_func

        # Check if the object is a coroutine function
        elif inspect.iscoroutinefunction(coro_or_func):
            # Return the coroutine object
            return coro_or_func()

        # If the object is not a coroutine or coroutine function
        raise NotACoroutineError(f"Object {coro_or_func} is not a coroutine.")

    @classmethod
    def _sync_run(
        cls,
        coro_or_callable: Any,
        global_loop: bool = True,
        run_sync_if_not_coro: bool = False,
    ) -> Any:
        """
        Executes a coroutine synchronously. Optionally executes regular functions.

        :param coro_or_callable: The coroutine or callable to execute.
        :type coro_or_callable: Any

        :param global_loop: Whether to use the global loop or create a temporary loop.
        :type global_loop: bool

        :param run_sync_if_not_coro: Whether to run the callable synchronously if it is not a coroutine.
        :type run_sync_if_not_coro: bool

        :return: The result of the coroutine or callable.
        :rtype: Any
        """

        # Wrap non-coroutines if allowed
        if not cls.is_coroutine(coro_or_callable):
            # Check if run_sync_if_not_coro is True
            if run_sync_if_not_coro:
                # Run the callable synchronously
                return (
                    coro_or_callable()
                    if callable(coro_or_callable)
                    else coro_or_callable
                )
            else:
                # Raise NotACoroutineError if the object is not a coroutine
                raise NotACoroutineError(
                    f"Object {coro_or_callable} is not a coroutine."
                )

        # Prepare coroutine object
        coro_obj: Coroutine = cls._prepare_coroutine(coro_or_callable)

        try:
            # Get the running loop
            running_loop = asyncio.get_running_loop()

            # Run the coroutine
            future: Future = asyncio.run_coroutine_threadsafe(coro_obj, running_loop)

            # Check if the future is done
            if not future.done():
                # Wait for the future to complete
                future.result()

            # Return the result
            return future.result()
        except asyncio.CancelledError as ce:
            # Log the exception
            cls._LOGGER.exception(
                exception=ce,
                message=f"Coroutine {coro_or_callable} was cancelled.",
            )

            # Return None
            return None
        except asyncio.TimeoutError as te:
            # Log the exception
            cls._LOGGER.exception(
                exception=te,
                message=f"Coroutine {coro_or_callable} timed out.",
            )

            # Return None
            return None
        except RuntimeError as re:
            # Log the exception
            cls._LOGGER.exception(
                exception=re,
                message=f"Caught RuntimeError. Creating a new loop.",
            )

            # Get or create a new loop
            loop: asyncio.AbstractEventLoop = cls._get_or_create_loop(global_loop)

            try:
                # Run the coroutine
                return loop.run_until_complete(coro_obj)
            finally:
                # Close the loop if it is not persistent
                if not global_loop and not cls._TEMP_LOOP_PERSISTENT:
                    # Close the loop
                    loop.close()

                    # Set the temporary loop cache to None
                    cls._TEMP_LOOP_CACHE = None
        except Exception as e:
            # Log the exception
            cls._LOGGER.exception(
                exception=e,
                message=f"Caught an exception while running coroutine {coro_or_callable}. Re-raising.",
            )

            # Re-raise the exception to the caller
            raise e

    @classmethod
    def run(
        cls,
        coro_or_callable: Any,
        global_loop: bool = True,
        run_sync_if_not_coro: bool = False,
    ) -> Any:
        """
        Run a single coroutine or callable synchronously.

        :param coro_or_callable: The coroutine or callable to execute.
        :type coro_or_callable: Any

        :param global_loop: Whether to use the global loop or create a temporary loop.
        :type global_loop: bool

        :param run_sync_if_not_coro: Whether to run the callable synchronously if it is not a coroutine.
        :type run_sync_if_not_coro: bool

        :return: The result of the coroutine or callable.
        :rtype: Any
        """

        # Run the coroutine or callable
        return cls._sync_run(
            coro_or_callable=coro_or_callable,
            global_loop=global_loop,
            run_sync_if_not_coro=run_sync_if_not_coro,
        )

    @classmethod
    def bulk_run(
        cls,
        coros: List[Any],
        global_loop: bool = True,
        run_sync_if_not_coro: bool = False,
    ) -> List[Any]:
        """
        Run multiple coroutines or callables in parallel synchronously.

        :param coros: The list of coroutines or callables to execute.
        :type coros: List[Any]

        :param global_loop: Whether to use the global loop or create a temporary loop.
        :type global_loop: bool

        :param run_sync_if_not_coro: Whether to run the callable synchronously if it is not a coroutine.
        :type run_sync_if_not_coro: bool

        :return: The results of the coroutines or callables.
        :rtype: List[Any]
        """

        # Check if the list of coros is empty
        if not coros:
            # Return an empty list if no coros are provided
            return []

        # Initialize a list to hold the coros
        wrapped_coros: List[Coroutine] = []

        # Iterate over the list of coros
        for c in coros:
            # Check if the object is a coroutine
            if cls.is_coroutine(c):
                # Wrap the coroutine
                wrapped_coros.append(cls._prepare_coroutine(c))

            # Check if the object is a callable and run_sync_if_not_coro is True
            elif run_sync_if_not_coro:
                # Wrap the callable
                async def wrapper(func=c):
                    # Run the callable synchronously
                    return func() if callable(func) else func

                # Append the wrapper to the list of coros
                wrapped_coros.append(wrapper())
            else:
                # Raise NotACoroutineError if the object is not a coroutine
                raise NotACoroutineError(f"Object {c} is not a coroutine.")

        # Gather the coros
        gathered: Coroutine = asyncio.gather(*wrapped_coros)

        # Run the coros
        return cls._sync_run(
            coro_or_callable=gathered,
            global_loop=global_loop,
            run_sync_if_not_coro=run_sync_if_not_coro,
        )
