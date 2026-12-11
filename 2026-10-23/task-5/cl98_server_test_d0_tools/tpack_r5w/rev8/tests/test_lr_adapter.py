"""CL v0.98 note 2875e012... points 1-3 on the real torch of this machine (2.8.0+cpu here, 2.11.0+cu128 on the server): the adapter given verbose=True against the same
version's own class without it, the upstream configure_optimizers bytes, and the T2 construction check.  Local results; they do not stand in for a server run."""
import copy
import hashlib
import importlib.util
import os
import sys
import types
import unittest

import torch

import fixture_factory as ff  # noqa: F401  (puts the entry source on sys.path)
import entry_lr_adapter as adapter
import train_entry

HERE = os.path.dirname(os.path.abspath(__file__))
UPSTREAM = os.path.join(HERE, 'real_chain', 'unitraj', 'models', 'autobot', 'autobot.py')


def upstream_sha():
    with open(UPSTREAM, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()


UPSTREAM_SHA = upstream_sha()
REAL = torch.optim.lr_scheduler.MultiStepLR
MILESTONES = [10, 20, 30, 40, 50]


def network():
    torch.manual_seed(1)
    return torch.nn.Linear(3, 2)


def adam(net, **kwargs):
    return torch.optim.Adam(net.parameters(), lr=0.00075, eps=0.0001, **kwargs)


def walk(scheduler, optimizer, steps):
    """What one scheduler does over the steps: rate and whole state after each, starting with the state its constructor left."""
    out = [(copy.deepcopy(scheduler.state_dict()), [g['lr'] for g in optimizer.param_groups])]
    for _ in range(steps):
        optimizer.step()
        scheduler.step()
        out.append((copy.deepcopy(scheduler.state_dict()), [g['lr'] for g in optimizer.param_groups]))
    return out


def fake_module(**attrs):
    return types.SimpleNamespace(__name__='fake.autobot', **attrs)


def installed():
    module = fake_module(MultiStepLR=REAL)
    adapter.install(module, adapter.ADAPTER_DROP_VERBOSE)
    return module


def load_upstream():
    """The upstream bytes under their own name; only their base class is a stand-in, which configure_optimizers does not touch."""
    base = types.ModuleType('unitraj.models.base_model.base_model')
    base.BaseModel = torch.nn.Module
    names = {'unitraj': types.ModuleType('unitraj'), 'unitraj.models': types.ModuleType('unitraj.models'), 'unitraj.models.base_model': types.ModuleType('unitraj.models.base_model'), base.__name__: base}
    saved = {k: sys.modules.get(k) for k in names}
    sys.modules.update(names)
    try:
        spec = importlib.util.spec_from_file_location('upstream_autobot_under_test', UPSTREAM)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        for key, value in saved.items():
            if value is None:
                del sys.modules[key]
            else:
                sys.modules[key] = value
    return module


class AgainstTheNativeClass(unittest.TestCase):
    def test_this_torch_has_no_verbose_so_the_comparison_is_real(self):
        net = network()
        with self.assertRaisesRegex(TypeError, 'verbose'):
            REAL(adam(net), milestones=MILESTONES, gamma=0.5, verbose=True)

    def test_returns_the_real_object_with_the_arguments_forwarded(self):
        optimizer = adam(network())
        scheduler = installed().MultiStepLR(optimizer, milestones=MILESTONES, gamma=0.5, verbose=True)
        self.assertIs(type(scheduler), REAL)
        self.assertIs(scheduler.optimizer, optimizer)
        self.assertEqual(sorted(scheduler.milestones.elements()), MILESTONES)
        self.assertEqual((scheduler.gamma, scheduler.last_epoch), (0.5, 0))

    def test_positional_arguments_and_last_epoch_forwarded(self):
        def build(make, *extra, **kw):
            optimizer = adam(network())
            optimizer.param_groups[0]['initial_lr'] = 0.00075
            return make(optimizer, MILESTONES, 0.25, 12, *extra, **kw)
        ours, native = build(installed().MultiStepLR, verbose=False), build(REAL)
        self.assertEqual(ours.state_dict(), native.state_dict())
        self.assertEqual((ours.gamma, ours.last_epoch), (0.25, 13))

    def test_rates_and_every_state_equal_over_a_milestone(self):
        optimizer_a, optimizer_b = adam(network()), adam(network())
        ours = installed().MultiStepLR(optimizer_a, milestones=MILESTONES, gamma=0.5, verbose=True)
        native = REAL(optimizer_b, milestones=MILESTONES, gamma=0.5)
        walked_a, walked_b = walk(ours, optimizer_a, 25), walk(native, optimizer_b, 25)
        self.assertEqual(walked_a, walked_b)
        rates = [row[1][0] for row in walked_a]
        self.assertEqual(rates[9], 0.00075)
        self.assertEqual(rates[10], 0.00075 * 0.5)
        self.assertEqual(rates[20], 0.00075 * 0.25)

    def test_save_and_restore_equal(self):
        """Saved from each after step 9, restored into a new one of the other kind: the next steps equal, across the milestone."""
        optimizer_a, optimizer_b = adam(network()), adam(network())
        ours = installed().MultiStepLR(optimizer_a, milestones=MILESTONES, gamma=0.5, verbose=True)
        native = REAL(optimizer_b, milestones=MILESTONES, gamma=0.5)
        walk(ours, optimizer_a, 9)
        walk(native, optimizer_b, 9)
        saved_a, saved_b = copy.deepcopy(ours.state_dict()), copy.deepcopy(native.state_dict())
        self.assertEqual(saved_a, saved_b)
        expected = walk(native, optimizer_b, 5)
        new_opt_a, new_opt_b = adam(network()), adam(network())
        new_ours = installed().MultiStepLR(new_opt_a, milestones=MILESTONES, gamma=0.5, verbose=True)
        new_native = REAL(new_opt_b, milestones=MILESTONES, gamma=0.5)
        new_ours.load_state_dict(saved_b)
        new_native.load_state_dict(saved_a)
        self.assertEqual(new_ours.state_dict(), saved_a)
        for optimizer in (new_opt_a, new_opt_b):
            optimizer.param_groups[0]['lr'] = expected[0][1][0]
        self.assertEqual(walk(new_ours, new_opt_a, 5), expected)
        self.assertEqual(walk(new_native, new_opt_b, 5), expected)


class OtherArgumentErrorsStay(unittest.TestCase):
    def setUp(self):
        self.make = installed().MultiStepLR
        self.optimizer = adam(network())

    def test_an_unknown_keyword(self):
        with self.assertRaisesRegex(TypeError, 'other_word'):
            self.make(self.optimizer, milestones=MILESTONES, gamma=0.5, verbose=True, other_word=1)

    def test_milestones_missing(self):
        with self.assertRaisesRegex(TypeError, 'milestones'):
            self.make(self.optimizer, gamma=0.5, verbose=True)

    def test_verbose_by_position_is_not_dropped(self):
        with self.assertRaises(TypeError):
            self.make(self.optimizer, MILESTONES, 0.5, -1, True)

    def test_not_an_optimizer(self):
        with self.assertRaises(TypeError):
            self.make('no optimizer', milestones=MILESTONES, verbose=True)


class OnlyTheModuleLocalName(unittest.TestCase):
    def test_torch_class_and_other_modules_untouched(self):
        other = fake_module(MultiStepLR=REAL)
        module = installed()
        self.assertIsNot(module.MultiStepLR, REAL)
        self.assertIs(torch.optim.lr_scheduler.MultiStepLR, REAL)
        self.assertIs(other.MultiStepLR, REAL)

    def test_none_touches_nothing(self):
        module = fake_module(MultiStepLR=REAL)
        self.assertEqual(adapter.install(module, adapter.ADAPTER_NONE), {'mode': 'none', 'replaced': False})
        self.assertIs(module.MultiStepLR, REAL)

    def test_a_name_that_is_not_the_real_class_is_refused(self):
        for module in (fake_module(MultiStepLR=object), fake_module()):
            with self.assertRaises(adapter.AdapterRefused):
                adapter.install(module, adapter.ADAPTER_DROP_VERBOSE)

    def test_an_unknown_mode_is_refused(self):
        with self.assertRaises(adapter.AdapterRefused):
            adapter.install(fake_module(MultiStepLR=REAL), 'subclass')

    def test_a_second_load_in_one_process_keeps_the_one_adapter(self):
        module = installed()
        first = module.MultiStepLR
        record = adapter.install(module, adapter.ADAPTER_DROP_VERBOSE)
        self.assertIs(module.MultiStepLR, first)
        self.assertEqual(record['dropped_keyword'], 'verbose')


class UpstreamBytes(unittest.TestCase):
    """The upstream method itself, unchanged, unbound, on a small parameter holder."""

    def holder(self):
        net = network()
        return types.SimpleNamespace(parameters=net.parameters, config={'learning_rate': 0.00075, 'learning_rate_sched': MILESTONES})

    def test_without_the_adapter_this_torch_stops_at_the_keyword(self):
        module = load_upstream()
        with self.assertRaisesRegex(TypeError, 'verbose'):
            module.AutoBotEgo.configure_optimizers(self.holder())

    def test_with_the_adapter_it_builds_what_the_native_class_builds(self):
        module = load_upstream()
        adapter.install(module, adapter.ADAPTER_DROP_VERBOSE)
        (optimizer,), (scheduler,) = module.AutoBotEgo.configure_optimizers(self.holder())
        self.assertIs(type(optimizer), torch.optim.Adam)
        self.assertIs(type(scheduler), REAL)
        native_opt = adam(network())
        native = REAL(native_opt, milestones=MILESTONES, gamma=0.5)
        self.assertEqual(optimizer.param_groups[0]['eps'], 0.0001)
        self.assertEqual(walk(scheduler, optimizer, 12), walk(native, native_opt, 12))

    def test_upstream_file_unchanged_by_all_this(self):
        module = load_upstream()
        adapter.install(module, adapter.ADAPTER_DROP_VERBOSE)
        self.assertEqual(upstream_sha(), UPSTREAM_SHA)


class Model(torch.nn.Linear):
    def __init__(self, build):
        torch.manual_seed(1)
        super().__init__(3, 2)
        self.build = build

    def configure_optimizers(self):
        return self.build(self)


def pair(model, **kw):
    optimizer = adam(model)
    options = dict(milestones=MILESTONES, gamma=0.5)
    options.update(kw)
    return [optimizer], [REAL(optimizer, **options)]


class T2ConstructionCheck(unittest.TestCase):
    rt = types.SimpleNamespace(torch=torch)
    cfg = {'learning_rate': 0.00075, 'learning_rate_sched': MILESTONES}

    def check(self, build):
        return train_entry.optimizer_construction_check(self.rt, Model(build), self.cfg)

    def refused(self, build, word):
        with self.assertRaises(train_entry.Refused) as caught:
            self.check(build)
        self.assertIn(word, str(caught.exception))

    def test_a_real_pair_passes_and_is_recorded(self):
        record = self.check(pair)
        self.assertEqual(record['kind'], 'optimizer_construction_check')
        self.assertEqual(record['problems'], [])
        self.assertEqual(record['optimizer_type'], 'torch.optim.adam.Adam')
        self.assertEqual(record['scheduler_type'], 'torch.optim.lr_scheduler.MultiStepLR')
        self.assertTrue(record['scheduler_bound_to_optimizer'])
        self.assertEqual((record['milestones'], record['last_epoch'], record['optimizer_state_entries']), (MILESTONES, 0, 0))
        self.assertEqual(record['lr_hex'], [(0.00075).hex()])
        self.assertEqual(record['gamma_hex'], (0.5).hex())
        self.assertEqual(record['optimizer_settings']['eps'], '0.0001')

    def test_no_weight_changes(self):
        model = Model(pair)
        before = {k: v.clone() for k, v in model.state_dict().items()}
        train_entry.optimizer_construction_check(self.rt, model, self.cfg)
        for key, value in model.state_dict().items():
            self.assertTrue(torch.equal(before[key], value), key)
            self.assertIsNone(dict(model.named_parameters())[key].grad)

    def test_the_verbose_type_error_is_named_here(self):
        self.refused(lambda m: REAL(adam(m), milestones=MILESTONES, gamma=0.5, verbose=True), 'TypeError')

    def test_another_shape(self):
        self.refused(lambda m: adam(m), 'one optimizer and one scheduler')
        self.refused(lambda m: ([adam(m), adam(m)], pair(m)[1]), 'one optimizer and one scheduler')

    def test_another_optimizer_class(self):
        def build(m):
            optimizer = torch.optim.SGD(m.parameters(), lr=0.00075)
            return [optimizer], [REAL(optimizer, milestones=MILESTONES, gamma=0.5)]
        self.refused(build, 'optimizer is torch.optim.sgd.SGD')

    def test_a_subclass_is_not_the_real_scheduler(self):
        class Other(REAL):
            pass

        def build(m):
            optimizer = adam(m)
            return [optimizer], [Other(optimizer, milestones=MILESTONES, gamma=0.5)]
        self.refused(build, 'scheduler is')

    def test_tied_to_another_optimizer(self):
        self.refused(lambda m: ([adam(m)], pair(m)[1]), 'another optimizer')

    def test_parameters_missing(self):
        def build(m):
            optimizer = torch.optim.Adam([m.weight], lr=0.00075, eps=0.0001)
            return [optimizer], [REAL(optimizer, milestones=MILESTONES, gamma=0.5)]
        self.refused(build, 'exactly the model parameters')

    def test_other_rate_or_eps(self):
        def build(m, **kw):
            optimizer = torch.optim.Adam(m.parameters(), **kw)
            return [optimizer], [REAL(optimizer, milestones=MILESTONES, gamma=0.5)]
        self.refused(lambda m: build(m, lr=0.001, eps=0.0001), 'optimizer lr')
        self.refused(lambda m: build(m, lr=0.00075, eps=0.001), 'optimizer lr')

    def test_other_milestones_or_gamma(self):
        self.refused(lambda m: pair(m, milestones=[11, 20, 30, 40, 50]), 'milestones')
        self.refused(lambda m: pair(m, gamma=0.25), 'milestones')

    def test_a_scheduler_already_stepped(self):
        def build(m):
            (optimizer,), (scheduler,) = pair(m)
            optimizer.step()
            scheduler.step()
            return [optimizer], [scheduler]
        self.refused(build, 'nobody stepped')


if __name__ == '__main__':
    unittest.main()
