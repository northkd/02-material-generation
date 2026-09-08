import unittest
import numpy as np
import benchmark as b

class ProtocolTests(unittest.TestCase):
    def test_constant_state_geometry_and_periodicity(self):
        for shape in ([4,4],[2,3,3]):
            g=b.Geometry(shape)
            np.testing.assert_allclose(g.features(np.ones(g.n)),1.)
            s=b.random_state(np.random.default_rng(3),g.n,g.n//2)
            shifted=np.roll(s.reshape(shape),1,axis=0).ravel()
            np.testing.assert_allclose(g.features(s),g.features(shifted))

    def test_duplicate_states_have_no_diversity_bonus_and_cost_budget(self):
        g=b.Geometry([4,4]);o=b.Oracle(g,8,1.,-.2,.02,8)
        s=b.random_state(np.random.default_rng(4),16,8)
        for _ in range(8):o.evaluate(s)
        codes,w,_=o.fitted()
        self.assertEqual(len(codes),1);self.assertEqual(o.calls,8)
        self.assertAlmostEqual(float(1/(w@w)),1.)
        with self.assertRaises(RuntimeError):o.evaluate(s)

    def test_prior_and_mean_fit_satisfy_optimality(self):
        obs=np.array([-1.,-.25,.5]);prior=np.array([.1,.2,.3])
        w,lam=b.fit_weights(obs,prior,-.37,.03)
        self.assertAlmostEqual(w.sum(),1.)
        self.assertAlmostEqual(float(w@obs+.03**2*lam),-.37,places=9)

    def test_all_methods_use_exact_budget_and_fixed_counts(self):
        for method in b.METHODS:
            o=b.Oracle(b.Geometry([4,4]),6,1.,-.2,.02,129)
            runs=b.sample(method,o,42,[8,64,129])
            self.assertEqual(o.calls,129)
            self.assertEqual([r['budget'] for r in runs],[8,64,129])
            for r in runs:
                self.assertTrue(all(int(c).bit_count()==6 for c in r['codes']))
                self.assertEqual(len(r['codes']),len(set(r['codes'])))
                self.assertAlmostEqual(float(r['weights'].sum()),1.)

    def test_exact_reference_scores_zero(self):
        ref=b.enumerate_reference(b.CASES[0])
        m=b.evaluate(dict(codes=ref['codes'],weights=ref['posterior']),ref)
        self.assertAlmostEqual(m['microstate_tv'],0.)
        self.assertAlmostEqual(m['correlation_class_js'],0.)
        self.assertAlmostEqual(m['heldout_plaquette_error'],0.)
        self.assertAlmostEqual(m['support_probability'],1.)

if __name__ == '__main__':unittest.main()
